```markdown
# Reel-to-Itinerary Trip Planner ✈️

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

```

```