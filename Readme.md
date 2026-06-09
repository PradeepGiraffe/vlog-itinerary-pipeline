```markdown
# Reel-to-Itinerary Trip Planner ✈️

**📹 [Watch the 8min Loom Walkthrough Here](https://www.loom.com/share/16a6e2aef47549b5848bced6206eb659)**

An intelligence layer that bridges the gap between saving travel content and actually booking a trip. This application ingests a video URL or caption text, extracts the highlighted locations via Natural Language Processing (NLP), runs them through an API-based validation simulation, pairs them with a local tour catalog, and coordinates with a local Large Language Model (LLM) to generate personalized, cost-estimated itineraries tailored to different travel personas.

This architecture is built strictly to demonstrate data extraction pipelines, persona inference logic, and modular software engineering patterns.

---

## 🏗 Architecture & Data Flow Map

The pipeline enforces a strict separation of concerns, keeping the AI logic entirely decoupled from the routing and network presentation layers.


```

[ Frontend Client: index.html ]
│
▼ (Sends URL & Onboarding Preferences via JSON POST)
[ Backend Server: app.py (FastAPI) ]
│
├─► [ transcript.py ] ──► (Fetches text via youtube-transcript-api)
│         │
│         └─► (Extracts Named Entities [GPE] using SpaCy NLP)
│
├─► [ app.py (validate_with_google_places) ] ──► (Simulates coordinates & price tiers)
│
├─► [ tour_matcher.py ] ──► (Scans tours.json to find matching experiences)
│
├─► [ ollama_client.py ]
│         │
│         └─► [ prompts.py ] ──► (Injects places & tours into strict schema guidelines)
│                                     │
│                                     ▼ (Feeds formatted block to local LLM)
│                                [ Ollama Engine: Llama 3.2 ]
│
▼ (Returns structurally valid JSON payload)
[ Frontend Client: index.html ] ──► (Dynamically mounts tabs, cost structures, and day-cards)

```

### Execution Lifecycle

1. **Ingestion Layer (`static/index.html`):** Gathers target video metadata along with user budget, group type, duration, and pace preferences.
2. **Orchestration Layer (`app.py`):** Intercepts traffic at the `/api/plan` endpoint and sequentializes execution blocks.
3. **NLP Layer (`transcript.py`):** Downloads the caption payload and maps text frames through **SpaCy** (`en_core_web_sm`) to isolate Geopolitical Entities (GPE).
4. **Validation Layer (`app.py`):** Passes raw entities through `validate_with_google_places()` to anchor strings into reliable spatial concepts, trapping potential LLM hallucinations.
5. **Matching Engine (`tour_matcher.py`):** Runs target queries against the cross-referenced **`tours.json`** catalog to filter geographic activities.
6. **Prompt Layer (`prompts.py`):** Wraps data arrays inside structured system schemas forcing identical frontend parsing keys (`activity`, `accommodation`, `tours`).
7. **Inference Layer (`Ollama`):** Executes mathematical token generation using local weights to populate data fields.
8. **Presentation Layer (`static/index.html`):** Evaluates the returned JSON scheme to draw interactive timeline components, total cost cards, and bookable action blocks.

---

## 🚀 Quick Start & Setup

### Prerequisites
* Python 3.10 or higher installed locally.
* [Ollama App](https://ollama.com/) running locally on your hardware.

### Installation & Environment Setup

1. **Clone the project repository:**
   ```bash
   git clone <your-repository-url>
   cd <your-project-folder>

```

2. **Initialize a clean Python virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

```


3. **Install application dependencies:**
```bash
pip install fastapi uvicorn youtube-transcript-api spacy requests pydantic

```


4. **Provision the SpaCy linguistic processing model:**
```bash
python -m spacy download en_core_web_sm

```


5. **Pull the lightweight local LLM framework via Ollama:**
```bash
ollama pull llama3.2

```


6. **Boot up the asynchronous FastAPI server:**
```bash
uvicorn app:app --reload

```


7. **Access the application:**
Open your browser and navigate to `http://localhost:8000` to interact with the frontend interface.

---

## 🧪 Documented Test Cases

### 1. Multi-Destination YouTube Vlog (Standard Path)

* **Input URL:** `https://www.youtube.com/watch?v=Ek6Vs4b8O_I` (Global travel itinerary compilation)
* **Extraction Output:** `["Europe", "Portugal", "Iceland", "Greece", "Switzerland", "Italy"]`
* **Google API Mock Status:** `✅ Validated 6 places via mock Google API.`
* **Downstream Behavior:** Ollama mapped these destinations cleanly into separate day-cards, successfully matching entries like the *Lisbon Alfama Food & Wine Tour* directly to appropriate travel segments.

### 2. High-Density Caption Short Video (Regional Path)

* **Input URL:** `https://www.youtube.com/shorts/PVJziCVXVG0`
* **Extraction Output:** `["India", "Pangong", "North Sikkim", "Kerala"]`
* **Google API Mock Status:** `✅ Validated 4 places via mock Google API.`
* **Downstream Behavior:** System extracted complex geographic locations cleanly from subtitle frames. Ollama parsed the 4 items across a 7-day layout, outputting valid, unfragmented JSON structures.

### 3. Edge Case: Video Missing Closed Captions (Fallback Strategy)

* **Input URL:** `https://youtube.com/shorts/vague-no-cc-link`
* **Extraction Output:** `[]`
* **Pipeline Behavior:** The backend handles the empty transcript gracefully. Rather than spinning up resource-intensive LLM processes on empty arrays, it logs the exception, bypassing unnecessary loops, and signals a fallback message onto the user interface.

---

---

## 🚧 Known Limitations (The MVP Constraints)

**1. Instagram Reels Integration vs. Meta's Walled Garden**
* **Current State:** The MVP exclusively supports YouTube URLs using `youtube-transcript-api`. 
* **The Limitation:** While the assignment requested Instagram Reel support, Meta actively blocks unauthenticated scraping and does not expose a public subtitle URL. Integrating official Graph API Webhooks requires comprehensive OAuth flows and App Review processes that fall outside the scope of a rapid weekend prototype.

**2. Mocked API Layers (Google Places & Tour Catalogs)**
* **Current State:** To prevent cloud billing overages during development, the Google Places API validation and the GetYourGuide/Viator API integration are currently mocked.
* **The Limitation:** The pipeline validates extracted locations against a local catalog (`tours.json`) rather than querying live, real-world mapping and booking endpoints.

**3. Reliance on Pre-Existing Captions**
* **Current State:** The current ingestion layer requires the YouTube video to have an active subtitle track. It will fail on videos where the creator disabled auto-captions.

---

## 🚀 Future Scope & Production Roadmap

To transition this MVP into a scalable, production-ready data pipeline, the following architectural upgrades would be implemented:

**1. Universal Audio Extraction Pipeline**
Instead of relying on platform-specific text APIs, the production ingestion layer will use `yt-dlp` or `instaloader` to fetch the raw media stream. We will then extract the audio track using `FFmpeg` and process it through a fast, localized speech-to-text model (like **OpenAI Whisper - Tiny**). This completely decouples our pipeline from platform constraints and guarantees a transcript for every video.

**2. Asynchronous Task Queues for LLM Execution**
To solve the 30-second local LLM latency, the generation step will be decoupled from the main FastAPI thread. Incoming requests will be pushed to a **Redis + Celery** message queue. The client will immediately receive a "Processing" state and connect via WebSockets to receive the final JSON itinerary once the background worker finishes. 

**3. Enterprise API Integration**
The mocked endpoints will be replaced with live production keys:
* **Google Places API:** To resolve extracted entities to exact Lat/Lng coordinates and verify their current operational status.
* **GetYourGuide API:** To dynamically fetch real-time pricing and availability for tour recommendations.

---

## 📊 Scaling to 100K MAU: Cost Structure Analysis

Scaling this pipeline to 100,000 Monthly Active Users (MAU) requires shifting from local models to cloud infrastructure. Here is the back-of-the-envelope calculation:

**Assumptions:**
* 100,000 users requesting 1 trip generation per month.
* An average transcript yields 3 extracted cities/activities.
* We utilize an aggressive caching strategy (Redis). If a viral video is requested 10,000 times, the LLM/Places API only runs *once*. We assume a 30% cache hit rate for viral content.
* Net unique API executions: **70,000/month**.

**Estimated Infrastructure & API Costs (Monthly):**
* **LLM Tokens (e.g., OpenAI GPT-4o-mini or Claude 3 Haiku):** ~2,000 input tokens + 1,000 output tokens per run. At ~$0.45 per 1M tokens, 70k runs = **~$95/month**.
* **YouTube Data API v3:** Used only for metadata. Easily stays within the free daily quota of 10,000 units = **$0/month**.
* **Google Places API:** Validating ~3 places per run (210,000 calls). Using the 'Find Place' SKU (~$17 per 1000 calls) = **~$3,570/month** (Note: A dedicated caching database for geocoded locations would drop this by 80%).
* **Tours API (GetYourGuide / Viator):** These are typically free to query as they are affiliate revenue drivers. They *generate* money rather than cost money = **$0/month**.
* **Cloud Hosting & Redis Cache:** AWS/GCP serverless compute (Cloud Run) + managed Redis instance = **~$150/month**.

**Total Estimated Cloud Cost: ~$3,815 / month** (Highly optimized via caching and lightweight LLMs).