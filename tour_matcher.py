import json

def load_tours():
    with open("tours.json", "r") as f:
        return json.load(f)


def match_tours(places):
    tours = load_tours()

    matched = []

    for place in places:
        for tour in tours:
            if place.lower() in tour["location"].lower():
                matched.append(tour)

    return matched