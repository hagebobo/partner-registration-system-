"""Vercel serverless function - Partner Registration System."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
import os

# ==================== CONFIGURATION ====================
try:
    SUPABASE_URL = os.getenv("SUPABASE_URL")
    SUPABASE_KEY = os.getenv("SUPABASE_KEY")

    if not SUPABASE_URL or not SUPABASE_KEY:
        raise ValueError(
            "Missing Supabase credentials. Please set SUPABASE_URL and SUPABASE_KEY "
            "as environment variables in Vercel"
        )

    # Import Supabase after checking credentials
    from supabase import create_client, Client
    
    # Create Supabase client
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
    SUPABASE_AVAILABLE = True
except Exception as e:
    print(f"Warning: Supabase not available: {e}")
    supabase = None
    SUPABASE_AVAILABLE = False

# ==================== DATA MODELS ====================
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

# ==================== REGISTRATION SERVICE ====================
class RegistrationService:
    """Service for handling partner registration operations."""
    
    def __init__(self):
        self.supabase = supabase
    
    def check_existing_partner(self, email: str) -> Optional[Partner]:
        """Check if a partner with the given email already exists."""
        try:
            response = self.supabase.table("partners").select("*").eq("email", email).execute()
            
            if response.data and len(response.data) > 0:
                return Partner(**response.data[0])
            return None
        except Exception as e:
            print(f"Error checking existing partner: {e}")
            return None
    
    def register_partner(self, partner_data: PartnerCreate) -> RegistrationResponse:
        """Register a new partner or handle duplicate registration."""
        # Check if partner already exists
        existing_partner = self.check_existing_partner(partner_data.email)
        
        if existing_partner:
            # Partner already registered - increment registration count
            new_count = existing_partner.registration_count + 1
            
            try:
                update_response = self.supabase.table("partners").update({
                    "registration_count": new_count,
                    "updated_at": datetime.utcnow().isoformat()
                }).eq("email", partner_data.email).execute()
                
                if update_response.data and len(update_response.data) > 0:
                    updated_partner = Partner(**update_response.data[0])
                    
                    return RegistrationResponse(
                        success=False,
                        message=f"⚠️ Sorry! The person you're trying to register ({partner_data.name}) "
                                f"has been registered {new_count} times. Please try to register another person! 😂",
                        partner=updated_partner,
                        is_duplicate=True
                    )
            except Exception as e:
                return RegistrationResponse(
                    success=False,
                    message=f"Error updating registration count: {str(e)}",
                    partner=existing_partner,
                    is_duplicate=True
                )
        
        # Register new partner
        try:
            insert_response = self.supabase.table("partners").insert({
                "name": partner_data.name,
                "email": partner_data.email,
                "phone": partner_data.phone,
                "company": partner_data.company,
                "registration_count": 1
            }).execute()
            
            if insert_response.data and len(insert_response.data) > 0:
                new_partner = Partner(**insert_response.data[0])
                
                return RegistrationResponse(
                    success=True,
                    message=f"✅ Successfully registered {partner_data.name}!",
                    partner=new_partner,
                    is_duplicate=False
                )
            else:
                return RegistrationResponse(
                    success=False,
                    message="Failed to register partner. No data returned.",
                    is_duplicate=False
                )
                
        except Exception as e:
            return RegistrationResponse(
                success=False,
                message=f"Error registering partner: {str(e)}",
                is_duplicate=False
            )
    
    def get_partner_by_email(self, email: str) -> Optional[Partner]:
        """Get partner information by email."""
        return self.check_existing_partner(email)
    
    def get_all_partners(self) -> List[Partner]:
        """Get all registered partners."""
        try:
            response = self.supabase.table("partners").select("*").order("created_at", desc=True).execute()
            
            if response.data:
                return [Partner(**partner) for partner in response.data]
            return []
        except Exception as e:
            print(f"Error fetching partners: {e}")
            return []
    
    def get_registration_stats(self) -> dict:
        """Get statistics about partner registrations."""
        try:
            partners = self.get_all_partners()
            
            total_partners = len(partners)
            total_attempts = sum(p.registration_count for p in partners)
            duplicates = [p for p in partners if p.registration_count > 1]
            
            return {
                "total_partners": total_partners,
                "total_registration_attempts": total_attempts,
                "duplicate_attempts": len(duplicates),
                "most_registered": max(partners, key=lambda p: p.registration_count).__dict__ if partners else None
            }
        except Exception as e:
            print(f"Error getting stats: {e}")
            return {}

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

# Initialize registration service
registration_service = RegistrationService()

# ==================== API ENDPOINTS ====================
@app.get("/")
def read_root():
    """Root endpoint with API information."""
    return {
        "message": "Partner Registration System API",
        "version": "1.0.0",
        "status": "running",
        "supabase_connected": SUPABASE_AVAILABLE,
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
    """
    Register a new partner.
    
    If the partner already exists (by email), returns a message
    indicating duplicate registration and increments the count.
    """
    if not SUPABASE_AVAILABLE:
        raise HTTPException(
            status_code=503, 
            detail="Database not available. Please check environment variables."
        )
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
