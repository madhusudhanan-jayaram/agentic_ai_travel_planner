@echo off
REM Start the FastAPI backend server
cd /d "%~dp0backend"
C:\Users\mukil\anaconda3\envs\agenticai3_12\python.exe -m uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
