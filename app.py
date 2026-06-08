from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
import json

# Import your custom modules
from transcript import get_transcript, extract_places
from tour_matcher import match_tours
from ollama_client import generate_trip_plans

app = FastAPI()

def validate_with_google_places(places_list):
    """
    MOCK FUNCTION: In a production environment, this would call the Google Places API 
    (Text Search) to validate the location, get Lat/Lng coordinates, and fetch the price tier.
    """
    validated_places = []
    
    for place in places_list:
        # Simulating a successful Google Places API response
        validated_places.append({
            "name": place,
            "lat": 0.0000, 
            "lng": 0.0000,
            "status": "VALIDATED"
        })
        
    print(f"✅ Validated {len(validated_places)} places via mock Google API.")
    
    # Return just the names back to the pipeline so Ollama can use them
    return [p["name"] for p in validated_places]

# Pydantic model to expect from your frontend HTML
class TripRequest(BaseModel):
    url: str
    travel_style: str
    group_type: str
    pace: str
    duration_days: int

@app.post("/api/plan")
@app.post("/api/plan")
async def plan_trip(req: TripRequest):
    # 1. Get text from video
    transcript = get_transcript(req.url)
    
    # 2. Extract raw places
    raw_places = extract_places(transcript)
    
    # 3. Validate them (F-02 Requirement)
    places = validate_with_google_places(raw_places)
    
    # 4. Match with tours.json
    tours = match_tours(places)
    
    # 5. Generate plans via Ollama
    plans = generate_trip_plans(
        places,
        tours,
        req.travel_style,
        req.group_type,
        req.pace,
        req.duration_days
    )

    print("\n=== RAW OLLAMA JSON ===")
    print(json.dumps(plans, indent=2))
    
    # 6. Return to frontend
    return {
        "places_found": places,
        "plans": plans.get("plans", [])
    }

# Mount the static folder so you can view your frontend at http://localhost:8000/
app.mount("/", StaticFiles(directory="static", html=True), name="static")

# Run with: uvicorn app:app --reload