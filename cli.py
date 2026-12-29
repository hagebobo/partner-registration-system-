"""Command-line interface for Partner Registration System."""
import sys
from src.models import PartnerCreate
from src.registration_service import RegistrationService
from src.database import init_database

def print_header():
    """Print CLI header."""
    print("=" * 60)
    print("    PARTNER REGISTRATION SYSTEM")
    print("=" * 60)
    print()

def print_menu():
    """Print main menu."""
    print("\nMain Menu:")
    print("1. Register a new partner")
    print("2. Check partner by email")
    print("3. View all partners")
    print("4. View registration statistics")
    print("5. Initialize database (show SQL)")
    print("6. Exit")
    print()

def register_partner_cli(service: RegistrationService):
    """Register a partner via CLI."""
    print("\n--- Register New Partner ---")
    
    name = input("Enter partner name: ").strip()
    if not name:
        print("❌ Name is required!")
        return
    
    email = input("Enter partner email: ").strip()
    if not email:
        print("❌ Email is required!")
        return
    
    phone = input("Enter partner phone (optional): ").strip() or None
    company = input("Enter partner company (optional): ").strip() or None
    
    partner_data = PartnerCreate(
        name=name,
        email=email,
        phone=phone,
        company=company
    )
    
    result = service.register_partner(partner_data)
    print(f"\n{result.message}")
    
    if result.partner:
        print(f"\nPartner Details:")
        print(f"  ID: {result.partner.id}")
        print(f"  Name: {result.partner.name}")
        print(f"  Email: {result.partner.email}")
        print(f"  Phone: {result.partner.phone or 'N/A'}")
        print(f"  Company: {result.partner.company or 'N/A'}")
        print(f"  Registration Count: {result.partner.registration_count}")

def check_partner_cli(service: RegistrationService):
    """Check if a partner exists."""
    print("\n--- Check Partner by Email ---")
    email = input("Enter email to search: ").strip()
    
    if not email:
        print("❌ Email is required!")
        return
    
    partner = service.get_partner_by_email(email)
    
    if partner:
        print(f"\n✅ Partner found!")
        print(f"  ID: {partner.id}")
        print(f"  Name: {partner.name}")
        print(f"  Email: {partner.email}")
        print(f"  Phone: {partner.phone or 'N/A'}")
        print(f"  Company: {partner.company or 'N/A'}")
        print(f"  Registration Count: {partner.registration_count}")
        print(f"  Created: {partner.created_at}")
    else:
        print(f"\n❌ No partner found with email: {email}")

def view_all_partners_cli(service: RegistrationService):
    """View all partners."""
    print("\n--- All Registered Partners ---")
    partners = service.get_all_partners()
    
    if not partners:
        print("No partners registered yet.")
        return
    
    print(f"\nTotal partners: {len(partners)}\n")
    
    for idx, partner in enumerate(partners, 1):
        print(f"{idx}. {partner.name} ({partner.email})")
        print(f"   Company: {partner.company or 'N/A'}")
        print(f"   Registration Count: {partner.registration_count}")
        print(f"   Created: {partner.created_at}")
        print()

def view_stats_cli(service: RegistrationService):
    """View registration statistics."""
    print("\n--- Registration Statistics ---")
    stats = service.get_registration_stats()
    
    if not stats:
        print("No statistics available.")
        return
    
    print(f"\nTotal Unique Partners: {stats.get('total_partners', 0)}")
    print(f"Total Registration Attempts: {stats.get('total_registration_attempts', 0)}")
    print(f"Duplicate Attempts: {stats.get('duplicate_attempts', 0)}")
    
    most_registered = stats.get('most_registered')
    if most_registered:
        print(f"\nMost Registered Partner:")
        print(f"  Name: {most_registered.name}")
        print(f"  Email: {most_registered.email}")
        print(f"  Times Registered: {most_registered.registration_count}")

def main():
    """Main CLI function."""
    print_header()
    
    try:
        service = RegistrationService()
        
        while True:
            print_menu()
            choice = input("Select an option (1-6): ").strip()
            
            if choice == "1":
                register_partner_cli(service)
            elif choice == "2":
                check_partner_cli(service)
            elif choice == "3":
                view_all_partners_cli(service)
            elif choice == "4":
                view_stats_cli(service)
            elif choice == "5":
                init_database()
            elif choice == "6":
                print("\n👋 Goodbye!")
                sys.exit(0)
            else:
                print("\n❌ Invalid option. Please select 1-6.")
            
            input("\nPress Enter to continue...")
    
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
