from fastapi import FastAPI
from backend.services.intelligence import run_intelligence_pipeline
from backend.db.db import init_db, save_result, get_all_results
import os

app = FastAPI(title="Health Intelligence API")

# --------------------------
# INIT DB ON START
# --------------------------
init_db()


# --------------------------
# MOCK EVENTS
# --------------------------
events = [
    {"title": "New guidance on AI diagnostic software validation"},
    {"title": "Phase III trial initiated for oncology imaging AI"},
]


# --------------------------
# ROOT
# --------------------------
@app.get("/")
def root():
    return {"status": "running"}


# --------------------------
# RUN PIPELINE
# --------------------------
@app.get("/run")
def run_pipeline():
    results = run_intelligence_pipeline(events)

    for r in results:
        save_result(r)

    return {"status": "ok", "processed": len(results)}


# --------------------------
# FEED FOR UI
# --------------------------
@app.get("/feed")
def feed():
    return get_all_results()


# --------------------------
# RESET DATABASE
# --------------------------
@app.post("/reset")
def reset_db():
    db_path = "storage/health_intel.db"

    if os.path.exists(db_path):
        os.remove(db_path)

    init_db()

    return {"status": "reset complete"}