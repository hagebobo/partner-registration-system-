"""Configuration module for Supabase connection."""
import os
from dotenv import load_dotenv

# Load environment variables from .env file (for local development)
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    raise ValueError(
        "Missing Supabase credentials. Please set SUPABASE_URL and SUPABASE_KEY "
        "as environment variables (Vercel) or in .env file (local development)"
    )
