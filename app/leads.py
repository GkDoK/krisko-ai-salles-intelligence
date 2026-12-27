from datetime import datetime
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, ConfigDict, Field, HttpUrl
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models import Lead

router = APIRouter(prefix="/leads", tags=["leads"])

def get_db():
    with SessionLocal() as session:
        yield session

class LeadCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    company: str = Field(min_length=1, max_length=200)
    industry: str = Field(min_length=1, max_length=120)
    website: HttpUrl | None = None
    notes: str = Field(default="", max_length=10000)

class LeadRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    company: str
    industry: str
    website: str | None
    notes: str
    created_at: datetime

@router.post("", response_model=LeadRead, status_code=201)
def create_lead(payload: LeadCreate, db: Session = Depends(get_db)):
    if payload.website and len(str(payload.website)) > 500:
        raise HTTPException(422, "Website URL exceeds 500 characters")
    lead = Lead(**payload.model_dump(exclude={"website"}), website=str(payload.website) if payload.website else None)
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return lead

@router.get("", response_model=list[LeadRead])
def list_leads(limit: int = Query(50, ge=1, le=100), offset: int = Query(0, ge=0), db: Session = Depends(get_db)):
    return db.scalars(select(Lead).order_by(Lead.created_at.desc(), Lead.id).offset(offset).limit(limit)).all()

@router.get("/{lead_id}", response_model=LeadRead)
def get_lead(lead_id: UUID, db: Session = Depends(get_db)):
    lead = db.get(Lead, lead_id)
    if lead is None:
        raise HTTPException(404, "Lead not found")
    return lead
