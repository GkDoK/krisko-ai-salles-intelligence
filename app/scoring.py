from typing import Literal
from pydantic import BaseModel, ConfigDict
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from app.leads import get_db
from app.models import Lead

router = APIRouter(tags=["scoring"])

class Signals(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    service_fit: Literal["unknown", "low", "medium", "high"] = "unknown"
    need_confirmed: bool = False
    budget_confirmed: bool = False
    decision_maker_confirmed: bool = False
    timeline_confirmed: bool = False

class Factor(BaseModel):
    name: str
    points: int
    maximum: int

class Score(BaseModel):
    score: int
    priority: Literal["low", "medium", "high"]
    factors: list[Factor]
    version: str = "rules-v1"

def calculate_score(signals: Signals) -> Score:
    factors = [
        Factor(name="service_fit", points={"unknown": 0, "low": 5, "medium": 15, "high": 30}[signals.service_fit], maximum=30),
        Factor(name="need_confirmed", points=25 if signals.need_confirmed else 0, maximum=25),
        Factor(name="budget_confirmed", points=20 if signals.budget_confirmed else 0, maximum=20),
        Factor(name="decision_maker_confirmed", points=15 if signals.decision_maker_confirmed else 0, maximum=15),
        Factor(name="timeline_confirmed", points=10 if signals.timeline_confirmed else 0, maximum=10),
    ]
    total = sum(f.points for f in factors)
    return Score(score=total, priority="high" if total >= 75 else "medium" if total >= 40 else "low", factors=factors)

@router.post("/leads/{lead_id}/score", response_model=Score)
def score_lead(lead_id: UUID, signals: Signals, db: Session = Depends(get_db)):
    if db.get(Lead, lead_id) is None:
        raise HTTPException(404, "Lead not found")
    return calculate_score(signals)
