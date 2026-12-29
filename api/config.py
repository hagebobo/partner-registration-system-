"""Configuration endpoint to provide Supabase credentials to frontend."""
from fastapi import FastAPI
from fastapi.responses import JSONResponse
import os

app = FastAPI()

@app.get("/")
def get_config():
    """Return Supabase configuration for frontend."""
    return JSONResponse({
        "supabaseUrl": os.getenv("SUPABASE_URL", ""),
        "supabaseKey": os.getenv("SUPABASE_KEY", "")
    })

handler = app
