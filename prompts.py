def get_trip_planner_prompt(places, matched_tours, persona):
    return f"""
    You are an expert travel planner. Create 3 distinct trip plans based on the places provided.
    Plan 1: Budget Backpacker
    Plan 2: Comfort Traveller
    Plan 3: Luxury Escape

    Places extracted from video:
    {places}
    
    Traveller profile:
    Budget: {persona.get('travel_style', 'budget')}
    Group: {persona.get('group_type', 'solo')}
    Pace: {persona.get('pace', 'moderate')}
    Duration: {persona.get('duration_days', 3)} days
    
    Available tours to match and place inside the days:
    {matched_tours}
    
    You MUST respond with ONLY valid JSON. 
    CRITICAL: You must fully populate EVERY field for ALL THREE plans. Do not use empty arrays or zeroes. Generate realistic estimated costs and daily itineraries tailored specifically to each persona.

    REQUIRED JSON STRUCTURE (Generate exactly 3 items in the "plans" array):
    {{
      "plans": [
        {{
          "persona": "Budget Backpacker",
          "title": "A catchy title for the budget trip",
          "summary": "A rich 2-sentence summary of the budget experience.",
          "highlights": ["Highlight 1", "Highlight 2", "Highlight 3"],
          "costs": {{
            "flights": 450,
            "accommodation_per_night": 40,
            "food_per_day": 25,
            "activities_total": 80,
            "transport": 50,
            "total_per_person": 645
          }},
          "itinerary": [
            {{
              "day": "Day 1",
              "location": "City Name",
              "activity": "A vivid description of what the user will do on this day.",
              "accommodation": "Hostel / Budget Stay",
              "tours": [
                {{
                  "title": "Name of a relevant tour from the available tours list",
                  "duration": "4h",
                  "price": 35
                }}
              ]
            }}
          ]
        }},
        {{
          "persona": "Comfort Traveller",
          "title": "A catchy title for the comfort trip",
          "summary": "A rich 2-sentence summary.",
          "highlights": ["Highlight 1", "Highlight 2"],
          "costs": {{
            "flights": 800,
            "accommodation_per_night": 120,
            "food_per_day": 50,
            "activities_total": 150,
            "transport": 80,
            "total_per_person": 1200
          }},
          "itinerary": [
            {{
              "day": "Day 1",
              "location": "City Name",
              "activity": "A comfortable day description.",
              "accommodation": "3-Star Hotel",
              "tours": []
            }}
          ]
        }},
        {{
          "persona": "Luxury Escape",
          "title": "A catchy title for the luxury trip",
          "summary": "A rich 2-sentence summary.",
          "highlights": ["Highlight 1", "Highlight 2"],
          "costs": {{
            "flights": 1500,
            "accommodation_per_night": 350,
            "food_per_day": 100,
            "activities_total": 300,
            "transport": 150,
            "total_per_person": 2400
          }},
          "itinerary": [
            {{
              "day": "Day 1",
              "location": "City Name",
              "activity": "A luxurious day description.",
              "accommodation": "5-Star Resort",
              "tours": []
            }}
          ]
        }}
      ]
    }}
    """