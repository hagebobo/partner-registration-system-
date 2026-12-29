"""Data models for partner registration."""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

class PartnerCreate(BaseModel):
    """Model for creating a new partner."""
    name: str = Field(..., min_length=1, max_length=255, description="Partner's full name")
    email: EmailStr = Field(..., description="Partner's email address")
    phone: Optional[str] = Field(None, max_length=50, description="Partner's phone number")
    company: Optional[str] = Field(None, max_length=255, description="Partner's company name")

class Partner(BaseModel):
    """Model representing a partner in the database."""
    id: int
    name: str
    email: str
    phone: Optional[str]
    company: Optional[str]
    registration_count: int
    created_at: datetime
    updated_at: datetime

class RegistrationResponse(BaseModel):
    """Response model for registration attempts."""
    success: bool
    message: str
    partner: Optional[Partner] = None
    is_duplicate: bool = False
