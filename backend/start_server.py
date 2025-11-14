"""
Start the FastAPI backend server for the AI Travel Planner
Run this from the backend directory: python start_server.py
"""
import uvicorn
import sys
from pathlib import Path

# Ensure we're in the backend directory
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

if __name__ == "__main__":
    uvicorn.run(
        "api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Auto-reload on code changes
        log_level="info"
    )
