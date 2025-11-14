import asyncio
from typing import List
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from autogen_agentchat.messages import TextMessage
import sys
from pathlib import Path

# Add backend directory to path for imports
backend_dir = Path(__file__).parent.parent
sys.path.insert(0, str(backend_dir))

from teams.travel_team import travel_team

# Create FastAPI app
app = FastAPI(
    title="AI Travel Planner API",
    description="AI-powered travel planning using multi-agent conversation",
    version="1.0.0"
)

# Configure CORS for Angular frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",  # Angular dev server
        "http://127.0.0.1:4200",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class TripRequest(BaseModel):
    destination: str
    days: int
    travelers: int
    budget: str
    interests: List[str]

class AgentMessage(BaseModel):
    role: str
    content: str
    timestamp: str = ""

class TripMetadata(BaseModel):
    destination: str
    days: int
    travelers: int
    budget: str
    interests: List[str]

class TripResponse(BaseModel):
    success: bool
    conversation: List[AgentMessage]
    summary: str
    metadata: TripMetadata

class Destination(BaseModel):
    name: str
    country: str
    emoji: str
    description: str = ""

class HealthResponse(BaseModel):
    status: str
    service: str
    version: str

# API Endpoints

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AI Travel Planner API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/api/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "AI Travel Planner",
        "version": "1.0.0"
    }

@app.post("/api/plan-trip", response_model=TripResponse)
async def plan_trip(request: TripRequest):
    """
    Generate a personalized trip itinerary using AI agents
    
    The agents work together in this order:
    1. Planner Agent - Creates overall trip structure and daily schedule
    2. Local Agent - Adds authentic local recommendations and hidden gems
    3. Travel Summary Agent - Integrates everything into final comprehensive plan
    """
    try:
        # Build the user message from request - tailored to agent capabilities
        interests_str = ", ".join(request.interests)
        
        # Create a detailed prompt that leverages each agent's strengths
        user_content = f"""Hello team! I need your help planning a trip to {request.destination}.

TRIP DETAILS:
- Destination: {request.destination}
- Duration: {request.days} days
- Number of travelers: {request.travelers} {"person" if request.travelers == 1 else "people"}
- Budget level: {request.budget}
- Main interests: {interests_str}

WHAT I NEED:

1. PLANNER AGENT: Please create a day-by-day itinerary structure including:
   - Best time to visit each attraction
   - Logical routing to minimize travel time
   - Mix of must-see attractions and unique experiences
   - Estimated costs aligned with {request.budget} budget
   - Meal suggestions (breakfast, lunch, dinner) for each day

2. LOCAL AGENT: Please enhance the plan with:
   - Authentic local restaurants (not tourist traps)
   - Hidden gems and off-the-beaten-path locations
   - Local customs and etiquette tips
   - Best neighborhoods to explore
   - Local events or markets worth visiting
   - Insider tips that only locals know

3. TRAVEL SUMMARY AGENT: Please provide the COMPLETE FINAL ITINERARY that includes:
   - Clear day-by-day schedule (Day 1, Day 2, etc.)
   - Specific venue names and addresses where possible
   - Estimated time for each activity
   - Transportation recommendations between locations
   - Budget breakdown by day
   - Important tips and reminders
   
Make the plan practical, exciting, and perfectly tailored to my interests: {interests_str}.
When complete, please respond with TERMINATE."""

        user_message = TextMessage(
            content=user_content,
            source="user"
        )
        
        # Run the travel team
        result = await travel_team.run(task=user_message)
        
        # Extract conversation messages
        conversation = []
        summary = ""
        
        for message in result.messages:
            agent_msg = AgentMessage(
                role=message.source,
                content=message.content
            )
            conversation.append(agent_msg)
            
            # The last message from travel_summary_agent is typically the summary
            if message.source == "travel_summary_agent":
                summary = message.content
        
        # If no summary found, use the last message
        if not summary and conversation:
            summary = conversation[-1].content
        
        return TripResponse(
            success=True,
            conversation=conversation,
            summary=summary,
            metadata=TripMetadata(
                destination=request.destination,
                days=request.days,
                travelers=request.travelers,
                budget=request.budget,
                interests=request.interests
            )
        )
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(
            status_code=500,
            detail=f"Error generating trip plan: {str(e)}"
        )

@app.get("/api/destinations")
async def get_destinations():
    """Get list of popular destinations"""
    destinations = [
        Destination(name="Paris", country="France", emoji="🇫🇷", description="City of Light and Romance"),
        Destination(name="Tokyo", country="Japan", emoji="🇯🇵", description="Modern Metropolis Meets Tradition"),
        Destination(name="New York", country="USA", emoji="🇺🇸", description="The City That Never Sleeps"),
        Destination(name="Barcelona", country="Spain", emoji="🇪🇸", description="Architecture and Beach Paradise"),
        Destination(name="Dubai", country="UAE", emoji="🇦🇪", description="Luxury and Innovation"),
        Destination(name="London", country="UK", emoji="🇬🇧", description="Historic and Contemporary"),
        Destination(name="Rome", country="Italy", emoji="🇮🇹", description="Eternal City of History"),
        Destination(name="Bali", country="Indonesia", emoji="🇮🇩", description="Island Paradise"),
    ]
    return {"destinations": destinations}

@app.get("/api/interests")
async def get_interests():
    """Get list of available interests"""
    interests = [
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
    return {"interests": interests}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
