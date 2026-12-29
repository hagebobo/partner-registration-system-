"""Simple test endpoint to verify Vercel works."""
from fastapi import FastAPI
from fastapi.responses import JSONResponse
import os

app = FastAPI()

@app.get("/")
def test():
    return {
        "status": "working",
        "environment": {
            "SUPABASE_URL": "SET" if os.getenv("SUPABASE_URL") else "NOT SET",
            "SUPABASE_KEY": "SET" if os.getenv("SUPABASE_KEY") else "NOT SET"
        }
    }

handler = app
