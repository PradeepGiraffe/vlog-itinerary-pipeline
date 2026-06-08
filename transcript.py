from youtube_transcript_api import YouTubeTranscriptApi
import spacy
import urllib.parse as urlparse

print("Loading SpaCy model...")
nlp = spacy.load("en_core_web_sm")

def extract_video_id(url: str) -> str:
    """Extracts the video ID from standard, shortened, or Shorts YouTube URLs."""
    if "v=" in url:
        parsed = urlparse.urlparse(url)
        return urlparse.parse_qs(parsed.query)["v"][0]
    elif "youtu.be/" in url:
        return url.split("youtu.be/")[1].split("?")[0]
    elif "/shorts/" in url:
        return url.split("/shorts/")[1].split("?")[0]
    return url 

def get_transcript(url: str) -> str:
    video_id = extract_video_id(url)
    print(f"Fetching transcript for video ID: {video_id}...")
    
    try:
        # Reverted to your exact working logic
        ytt = YouTubeTranscriptApi()
        transcript = ytt.fetch(video_id)
        
        full_text = ""
        for entry in transcript:
            # Handle both dictionary or object notation just in case
            if isinstance(entry, dict):
                full_text += entry.get('text', '') + "\n"
            else:
                full_text += getattr(entry, 'text', '') + "\n"
        
        print("\n=== TRANSCRIPT EXTRACTED ===")
        return full_text
        
    except Exception as e:
        print(f"Transcript Error: {e}")
        return ""

def extract_places(full_text: str) -> list:
    if not full_text:
        print("No transcript provided to extract_places.")
        return []
        
    print("Extracting places...")
    doc = nlp(full_text)

    places = []
    for ent in doc.ents:
        if ent.label_ in ["GPE", "LOC", "FAC"]:
            clean_place = ent.text.strip().replace('\n', ' ')
            if clean_place and clean_place not in places:
                places.append(clean_place)

    print("\n=== PLACES FOUND ===")
    if places:
        for place in places:
            print(f"📍 {place}")
    else:
        print("No places found in this video")

    return places