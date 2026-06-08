import requests
import json
from prompts import get_trip_planner_prompt

def ask_ollama(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2",
                "prompt": prompt,
                "stream": False,
                "format": "json" 
            }
        )
        
        res_data = response.json()
        
        # Check if Ollama returned a valid response
        if "response" not in res_data:
            print(f"Ollama API Error: {res_data}")
            return {"plans": []}
            
        return json.loads(res_data["response"])
        
    except Exception as e:
        print(f"Ollama Connection Error: {e}")
        return {"plans": []}

def generate_trip_plans(places, tours, travel_style, group_type, pace, duration_days):
    if not places:
        return {"plans": []} # Don't bother Ollama if there are no places
        
    persona = {
        "travel_style": travel_style,
        "group_type": group_type,
        "pace": pace,
        "duration_days": duration_days
    }
    
    prompt = get_trip_planner_prompt(places, tours, persona)
    print("Asking Ollama to generate trip plans... (This might take a few seconds)")
    trip_plans_json = ask_ollama(prompt)
    
    return trip_plans_json