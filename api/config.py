"""Configuration endpoint to provide Supabase credentials to frontend."""
from fastapi import FastAPI
from fastapi.responses import JSONResponse
import os

app = FastAPI()

@app.get("/config")
def get_config():
    """Return Supabase configuration for frontend."""
    supabase_url = os.getenv("SUPABASE_URL", "")
    supabase_key = os.getenv("SUPABASE_KEY", "")
    
    return JSONResponse({
        "supabaseUrl": supabase_url,
        "supabaseKey": supabase_key,
        "configured": bool(supabase_url and supabase_key)
    })

handler = app
