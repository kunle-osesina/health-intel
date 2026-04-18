
# 📘 Health Intelligence POC

A **real-time health intelligence system** for regulatory and clinical event monitoring in MedTech / AI diagnostics.

It ingests events, runs an intelligence pipeline, assigns impact scores, and exposes results via an API + dashboard.

---

# 🧠 System Overview

```text
Event Input
   ↓
Intelligence Pipeline (intelligence.py)
   ↓
Structured Output (category, impact, entities)
   ↓
Database Storage (db.py)
   ↓
FastAPI (/feed, /run)
   ↓
Streamlit Dashboard (Bloomberg-style UI)
```

---

# 🚀 Features

### ✔ Intelligence Engine

* Event classification (regulatory / clinical / general)
* Entity extraction
* Impact scoring (0–10)
* Action recommendations

### ✔ Backend API (FastAPI)

* `/run` → trigger pipeline
* `/feed` → fetch processed intelligence
* `/analyze` → single event analysis
* `/` → health check

### ✔ Dashboard (Streamlit)

* Bloomberg-style 3-panel layout
* Real-time feed
* Search filter
* Entity-based filtering
* Impact-based alert system

### ✔ Database Layer

* Stores intelligence results
* Enables persistent feed
* Powers dashboard

---

# 🏗 Project Structure

```text
health-intel-poc/
│
├── src/
│   ├── main.py              # FastAPI entrypoint
│   ├── intelligence.py     # Core intelligence pipeline
│   ├── db.py               # Data persistence layer
│   ├── dashboard.py        # Streamlit UI
│
├── venv/                   # Virtual environment
├── requirements.txt        # Dependencies
└── README.md
```

---

# ⚙️ Installation

## 1. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

## 2. Install dependencies

```bash
pip install fastapi uvicorn streamlit requests
```

If using OpenAI later:

```bash
pip install openai
```

---

# ▶️ How to Run

## Step 1 — Start Backend (FastAPI)

```bash
python -m uvicorn src.main:app --reload
```

API runs at:

```
http://127.0.0.1:8000
```

---

## Step 2 — Start Dashboard (Streamlit)

Open a NEW terminal:

```bash
python -m streamlit run src/dashboard.py
```

Dashboard runs at:

```
http://localhost:8501
```

---

# 🔌 API Endpoints

## Health Check

```http
GET /
```

---

## Run Intelligence Pipeline

```http
GET /run
```

Returns:

* processed events
* impact scores
* structured intelligence output

---

## Feed (Dashboard Data Source)

```http
GET /feed
```

Returns:

* stored intelligence results

---

## Analyze Single Event

```http
POST /analyze
```

Body:

```json
{
  "title": "New AI diagnostic regulation update"
}
```

---

# 🧠 Intelligence Output Schema

Each event is transformed into:

```json
{
  "intelligence": {
    "event": "...",
    "category": "regulatory | clinical | general",
    "entities": ["EMA", "AI diagnostics"],
    "impact_score": 8,
    "summary": "...",
    "why_it_matters": "...",
    "recommended_action": "..."
  },
  "alert": {
    "alert_level": "HIGH | MEDIUM | LOW",
    "impact_score": 8,
    "title": "...",
    "recommended_action": "..."
  }
}
```

---

# 📊 Dashboard Features

### 🧠 Intelligence Feed

* Structured event breakdown
* Impact scoring
* Category tagging

### 🚨 Alert Panel

* HIGH / MEDIUM / LOW signals
* Clinical + regulatory prioritization

### 🔍 Search

* Filter events by keyword

### 🧩 Entity Filtering

* Click event → filter view

### 🔄 Auto Refresh

* Live feed updates every 10s

---

# 🧪 Example Events

```python
events = [
    {"title": "New guidance on AI diagnostic software validation"},
    {"title": "Phase III trial initiated for oncology imaging AI"}
]
```

---

# 🧱 Architecture Notes

### Backend

* FastAPI handles routing
* Pipeline is synchronous (POC stage)
* DB layer is abstracted (replaceable with SQLite/Postgres)

### Frontend

* Streamlit acts as lightweight intelligence terminal
* Polls `/feed` endpoint

### Intelligence Layer

* Currently rule-based / mocked
* Designed to later integrate LLM (OpenAI / local model)

---

# 🔜 Next Upgrades (Roadmap)

### Phase 1 (Current)

* ✔ Mock intelligence pipeline
* ✔ Basic DB storage
* ✔ Streamlit dashboard

---

### Phase 2 (Recommended next)

* Real SQLite/Postgres DB
* Timestamped event tracking
* Deduplication engine

---

### Phase 3 (Advanced)

* WebSocket real-time feed
* LLM-powered reasoning (GPT / local model)
* Entity graph (MedTech knowledge graph)

---

### Phase 4 (Product level)

* Multi-tenant SaaS architecture
* Authentication (JWT)
* Alert routing (email / Slack)
* Compliance monitoring modules

---

# ⚠️ Common Issues

### ❌ "ModuleNotFoundError: src"

Run with:

```bash
python -m uvicorn src.main:app --reload
```

---

### ❌ Streamlit shows empty feed

Ensure:

* backend is running
* `/feed` endpoint exists
* `/run` has been executed once

---

# 🧠 Summary

This POC is a **foundation for a MedTech intelligence system**:

* ingest events
* structure intelligence
* score impact
* display insights in real time

