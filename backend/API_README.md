# AI Travel Planner - Backend API

## FastAPI Backend for Angular Frontend

This backend provides REST API endpoints for the AI Travel Planner application.

## Setup

1. **Activate your conda environment:**
```powershell
conda activate agenticai3_12
```

2. **Install dependencies** (if not already installed):
```powershell
pip install -r requirements.txt
```

3. **Set up environment variables:**
Make sure your `.env` file exists in the root directory with:
```
OPENAI_API_KEY=your-api-key-here
```

## Running the Server

### Option 1: Using the batch script (EASIEST - Windows)
From the project root directory:
```powershell
.\start_backend.bat
```

### Option 2: Using the Python startup script
```powershell
cd backend
C:\Users\mukil\anaconda3\envs\agenticai3_12\python.exe start_server.py
```

### Option 3: Using uvicorn directly from backend directory
```powershell
cd backend
C:\Users\mukil\anaconda3\envs\agenticai3_12\python.exe -m uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

The server will start at: **http://localhost:8000**

## API Documentation

Once the server is running, you can access:

- **Interactive API Docs (Swagger)**: http://localhost:8000/docs
- **Alternative API Docs (ReDoc)**: http://localhost:8000/redoc
- **API Base URL**: http://localhost:8000

## API Endpoints

### GET /
Root endpoint with API information

### GET /api/health
Health check endpoint
```json
{
  "status": "healthy",
  "service": "AI Travel Planner",
  "version": "1.0.0"
}
```

### POST /api/plan-trip
Generate a personalized trip itinerary

**Request Body:**
```json
{
  "destination": "Paris, France",
  "days": 5,
  "travelers": 2,
  "budget": "Mid-range",
  "interests": ["Culture & History", "Food & Dining"]
}
```

**Response:**
```json
{
  "success": true,
  "conversation": [
    {
      "role": "planner_agent",
      "content": "I'll create a 5-day Paris itinerary...",
      "timestamp": ""
    },
    {
      "role": "local_agent",
      "content": "Here are authentic local recommendations...",
      "timestamp": ""
    },
    {
      "role": "travel_summary_agent",
      "content": "Complete itinerary summary...",
      "timestamp": ""
    }
  ],
  "summary": "Day 1: Arrival and Eiffel Tower...",
  "metadata": {
    "destination": "Paris, France",
    "days": 5,
    "travelers": 2,
    "budget": "Mid-range",
    "interests": ["Culture & History", "Food & Dining"]
  }
}
```

### GET /api/destinations
Get list of popular destinations

**Response:**
```json
{
  "destinations": [
    {
      "name": "Paris",
      "country": "France",
      "emoji": "🇫🇷",
      "description": "City of Light and Romance"
    }
  ]
}
```

### GET /api/interests
Get list of available interests

**Response:**
```json
{
  "interests": [
    "Culture & History",
    "Food & Dining",
    "Adventure & Outdoor",
    "Shopping",
    "Nightlife",
    "Relaxation & Wellness",
    "Art & Museums",
    "Nature & Wildlife",
    "Photography",
    "Local Experiences"
  ]
}
```

## CORS Configuration

The API is configured to accept requests from:
- `http://localhost:4200` (Angular dev server)
- `http://127.0.0.1:4200`

## Testing the API

### Using curl:
```powershell
# Health check
curl http://localhost:8000/api/health

# Get destinations
curl http://localhost:8000/api/destinations

# Plan a trip (PowerShell)
$body = @{
    destination = "Paris, France"
    days = 5
    travelers = 2
    budget = "Mid-range"
    interests = @("Culture & History", "Food & Dining")
} | ConvertTo-Json

Invoke-RestMethod -Uri http://localhost:8000/api/plan-trip -Method Post -Body $body -ContentType "application/json"
```

### Using the Swagger UI:
1. Open http://localhost:8000/docs
2. Try out the endpoints directly in the browser

## Architecture

- **FastAPI**: Modern, fast web framework for building APIs
- **Pydantic**: Data validation using Python type annotations
- **CORS Middleware**: Allows Angular frontend to communicate with the API
- **AutoGen**: Multi-agent conversation system for travel planning

## Troubleshooting

### Port already in use
If port 8000 is already in use, you can change it:
```powershell
python -m uvicorn api.main:app --reload --port 8001
```
(Don't forget to update `environment.ts` in the Angular app)

### Import errors
Make sure you're running from the correct directory and the conda environment is activated.

### OpenAI API errors
Verify your `.env` file contains a valid `OPENAI_API_KEY`.

## Development

The server runs with auto-reload enabled, so any changes to the code will automatically restart the server.

## Project Structure

```
backend/
├── api/
│   └── main.py          # FastAPI application with all endpoints
├── agents/              # AI agent implementations
├── config/              # Configuration files
├── models/              # OpenAI model setup
├── teams/               # Agent team coordination
├── utils/               # Utility functions
├── start_server.py      # Server startup script
└── requirements.txt     # Python dependencies
```

## Next Steps

After starting the backend:
1. Start the Angular frontend: `cd frontend/angular-app && npm start`
2. Open http://localhost:4200 in your browser
3. Start planning trips!
