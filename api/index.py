"""Vercel serverless function entry point."""
import sys
import os

# Add parent directory to path to import src modules
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from main import app

# This is required for Vercel
handler = app
