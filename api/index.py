"""Vercel serverless function - Partner Registration System."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
import os

# ==================== DATA MODELS ====================
class PartnerCreate(BaseModel):
    """Model for creating a new partner."""
    name: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    phone: Optional[str] = Field(None, max_length=50)
    company: Optional[str] = Field(None, max_length=255)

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

# ==================== FASTAPI APP ====================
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

# ==================== LAZY LOAD SUPABASE ====================
_supabase_client = None

def get_supabase():
    """Lazy load Supabase client."""
    global _supabase_client
    if _supabase_client is None:
        try:
            from supabase import create_client
            SUPABASE_URL = os.getenv("SUPABASE_URL")
            SUPABASE_KEY = os.getenv("SUPABASE_KEY")
            
            if not SUPABASE_URL or not SUPABASE_KEY:
                raise ValueError("Missing Supabase credentials")
            
            _supabase_client = create_client(SUPABASE_URL, SUPABASE_KEY)
        except Exception as e:
            raise HTTPException(
                status_code=503,
                detail=f"Database connection failed: {str(e)}"
            )
    return _supabase_client

# ==================== API ENDPOINTS ====================
@app.get("/")
def read_root():
    """Root endpoint with API information."""
    env_check = {
        "SUPABASE_URL": "✓" if os.getenv("SUPABASE_URL") else "✗",
        "SUPABASE_KEY": "✓" if os.getenv("SUPABASE_KEY") else "✗"
    }
    
    return {
        "message": "Partner Registration System API",
        "version": "1.0.0",
        "status": "running",
        "environment": env_check,
        "endpoints": {
            "POST /api/register": "Register a new partner",
            "GET /api/partners": "Get all partners",
            "GET /api/partners/{email}": "Get partner by email",
            "GET /api/stats": "Get registration statistics",
            "GET /api/docs": "Interactive API documentation"
        }
    }

@app.post("/register", response_model=RegistrationResponse)
def register_partner(partner: PartnerCreate):
    """Register a new partner with duplicate detection."""
    try:
        supabase = get_supabase()
        
        # Check if partner exists
        response = supabase.table("partners").select("*").eq("email", partner.email).execute()
        
        if response.data and len(response.data) > 0:
            # Partner exists - increment count
            existing = response.data[0]
            new_count = existing['registration_count'] + 1
            
            update_response = supabase.table("partners").update({
                "registration_count": new_count,
                "updated_at": datetime.utcnow().isoformat()
            }).eq("email", partner.email).execute()
            
            if update_response.data and len(update_response.data) > 0:
                updated_partner = Partner(**update_response.data[0])
                return RegistrationResponse(
                    success=False,
                    message=f"⚠️ Sorry! The person you're trying to register ({partner.name}) "
                            f"has been registered {new_count} times. Please try to register another person! 😂",
                    partner=updated_partner,
                    is_duplicate=True
                )
        
        # Register new partner
        insert_response = supabase.table("partners").insert({
            "name": partner.name,
            "email": partner.email,
            "phone": partner.phone,
            "company": partner.company,
            "registration_count": 1
        }).execute()
        
        if insert_response.data and len(insert_response.data) > 0:
            new_partner = Partner(**insert_response.data[0])
            return RegistrationResponse(
                success=True,
                message=f"✅ Successfully registered {partner.name}!",
                partner=new_partner,
                is_duplicate=False
            )
        else:
            raise HTTPException(status_code=500, detail="Failed to register partner")
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

@app.get("/partners", response_model=List[Partner])
def get_all_partners():
    """Get all registered partners."""
    try:
        supabase = get_supabase()
        response = supabase.table("partners").select("*").order("created_at", desc=True).execute()
        
        if response.data:
            return [Partner(**partner) for partner in response.data]
        return []
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/partners/{email}", response_model=Partner)
def get_partner_by_email(email: str):
    """Get a partner by their email address."""
    try:
        supabase = get_supabase()
        response = supabase.table("partners").select("*").eq("email", email).execute()
        
        if response.data and len(response.data) > 0:
            return Partner(**response.data[0])
        raise HTTPException(status_code=404, detail="Partner not found")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/stats")
def get_stats():
    """Get registration statistics."""
    try:
        supabase = get_supabase()
        response = supabase.table("partners").select("*").execute()
        
        if not response.data:
            return {
                "total_partners": 0,
                "total_registration_attempts": 0,
                "duplicate_attempts": 0
            }
        
        partners = [Partner(**p) for p in response.data]
        total_partners = len(partners)
        total_attempts = sum(p.registration_count for p in partners)
        duplicates = [p for p in partners if p.registration_count > 1]
        
        result = {
            "total_partners": total_partners,
            "total_registration_attempts": total_attempts,
            "duplicate_attempts": len(duplicates)
        }
        
        if partners:
            most_registered = max(partners, key=lambda p: p.registration_count)
            result["most_registered"] = {
                "name": most_registered.name,
                "email": most_registered.email,
                "count": most_registered.registration_count
            }
        
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Vercel handler
handler = app
