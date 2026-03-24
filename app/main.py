from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db import Base, SessionLocal, engine
from app.models import CustomerEvent
from app.schemas import EventCreate, EventResponse

app = FastAPI(title="Python Customer Analytics Platform")
Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root() -> dict[str, str]:
    return {"service": "python-customer-analytics-platform", "status": "ok"}


@app.post("/events", response_model=EventResponse)
def create_event(payload: EventCreate, db: Session = Depends(get_db)):
    event = CustomerEvent(
        customer_id=payload.customer_id,
        event_type=payload.event_type,
        amount=payload.amount,
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return event


@app.get("/customers/{customer_id}/metrics")
def customer_metrics(customer_id: str, db: Session = Depends(get_db)):
    q = (
        select(
            func.count(CustomerEvent.id).label("events"),
            func.coalesce(func.sum(CustomerEvent.amount), 0.0).label("total_amount"),
        )
        .where(CustomerEvent.customer_id == customer_id)
    )
    result = db.execute(q).one()
    if result.events == 0:
        raise HTTPException(status_code=404, detail="customer has no events")
    return {"customer_id": customer_id, "events": int(result.events), "total_amount": float(result.total_amount)}


@app.get("/analytics/cohorts")
def cohorts(db: Session = Depends(get_db)):
    q = (
        select(
            CustomerEvent.event_type,
            func.count(CustomerEvent.id).label("count"),
            func.coalesce(func.sum(CustomerEvent.amount), 0.0).label("amount_sum"),
        )
        .group_by(CustomerEvent.event_type)
        .order_by(func.count(CustomerEvent.id).desc())
    )
    rows = db.execute(q).all()
    return [
        {"event_type": r.event_type, "count": int(r.count), "amount_sum": float(r.amount_sum)}
        for r in rows
    ]
