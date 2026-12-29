"""Database connection and operations for Supabase."""
from supabase import create_client, Client
from src.config import SUPABASE_URL, SUPABASE_KEY

# Create Supabase client
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def init_database():
    """
    Initialize the database table.
    
    You need to create this table in your Supabase dashboard:
    
    CREATE TABLE partners (
        id BIGSERIAL PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        email VARCHAR(255) UNIQUE NOT NULL,
        phone VARCHAR(50),
        company VARCHAR(255),
        registration_count INTEGER DEFAULT 1,
        created_at TIMESTAMPTZ DEFAULT NOW(),
        updated_at TIMESTAMPTZ DEFAULT NOW()
    );
    
    CREATE INDEX idx_partners_email ON partners(email);
    CREATE INDEX idx_partners_name ON partners(name);
    """
    print("Database initialization instructions:")
    print("=" * 60)
    print("Please run the following SQL in your Supabase SQL editor:")
    print()
    print("""
CREATE TABLE IF NOT EXISTS partners (
    id BIGSERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(50),
    company VARCHAR(255),
    registration_count INTEGER DEFAULT 1,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_partners_email ON partners(email);
CREATE INDEX IF NOT EXISTS idx_partners_name ON partners(name);
    """)
    print("=" * 60)

def get_supabase_client() -> Client:
    """Get the Supabase client instance."""
    return supabase
