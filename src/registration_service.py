"""Partner registration service with duplicate detection."""
from typing import Optional
from datetime import datetime
from src.database import get_supabase_client
from src.models import PartnerCreate, Partner, RegistrationResponse

class RegistrationService:
    """Service for handling partner registration operations."""
    
    def __init__(self):
        self.supabase = get_supabase_client()
    
    def check_existing_partner(self, email: str) -> Optional[Partner]:
        """
        Check if a partner with the given email already exists.
        
        Args:
            email: Partner's email address
            
        Returns:
            Partner object if exists, None otherwise
        """
        try:
            response = self.supabase.table("partners").select("*").eq("email", email).execute()
            
            if response.data and len(response.data) > 0:
                return Partner(**response.data[0])
            return None
        except Exception as e:
            print(f"Error checking existing partner: {e}")
            return None
    
    def register_partner(self, partner_data: PartnerCreate) -> RegistrationResponse:
        """
        Register a new partner or handle duplicate registration.
        
        Args:
            partner_data: Partner information to register
            
        Returns:
            RegistrationResponse with success status and message
        """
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
        """
        Get partner information by email.
        
        Args:
            email: Partner's email address
            
        Returns:
            Partner object if found, None otherwise
        """
        return self.check_existing_partner(email)
    
    def get_all_partners(self) -> list[Partner]:
        """
        Get all registered partners.
        
        Returns:
            List of Partner objects
        """
        try:
            response = self.supabase.table("partners").select("*").order("created_at", desc=True).execute()
            
            if response.data:
                return [Partner(**partner) for partner in response.data]
            return []
        except Exception as e:
            print(f"Error fetching partners: {e}")
            return []
    
    def get_registration_stats(self) -> dict:
        """
        Get statistics about partner registrations.
        
        Returns:
            Dictionary with registration statistics
        """
        try:
            partners = self.get_all_partners()
            
            total_partners = len(partners)
            total_attempts = sum(p.registration_count for p in partners)
            duplicates = [p for p in partners if p.registration_count > 1]
            
            return {
                "total_partners": total_partners,
                "total_registration_attempts": total_attempts,
                "duplicate_attempts": len(duplicates),
                "most_registered": max(partners, key=lambda p: p.registration_count) if partners else None
            }
        except Exception as e:
            print(f"Error getting stats: {e}")
            return {}
