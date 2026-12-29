"""Vercel serverless function entry point."""
import sys
from pathlib import Path

# Add the parent directory to Python path
root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import os

# Import our models and service
from src.models import PartnerCreate, RegistrationResponse, Partner
from src.registration_service import RegistrationService

# Create the FastAPI app
app = FastAPI(
    title="Partner Registration System",
    description="API for registering partners with duplicate detection",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize registration service
registration_service = RegistrationService()

@app.get("/")
def read_root():
    """Root endpoint with API information."""
    return {
        "message": "Partner Registration System API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "POST /register": "Register a new partner",
            "GET /partners": "Get all partners",
            "GET /partners/{email}": "Get partner by email",
            "GET /stats": "Get registration statistics"
        }
    }

@app.post("/register", response_model=RegistrationResponse)
def register_partner(partner: PartnerCreate):
    """
    Register a new partner.
    
    If the partner already exists (by email), returns a message
    indicating duplicate registration and increments the count.
    """
    try:
        result = registration_service.register_partner(partner)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/partners", response_model=List[Partner])
def get_all_partners():
    """Get all registered partners."""
    try:
        partners = registration_service.get_all_partners()
        return partners
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/partners/{email}", response_model=Partner)
def get_partner_by_email(email: str):
    """Get a partner by their email address."""
    try:
        partner = registration_service.get_partner_by_email(email)
        if partner is None:
            raise HTTPException(status_code=404, detail="Partner not found")
        return partner
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/stats")
def get_stats():
    """Get registration statistics."""
    try:
        stats = registration_service.get_registration_stats()
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Vercel handler
handler = app
