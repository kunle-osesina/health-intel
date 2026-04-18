import os

# =========================================================
# 1. INTELLIGENCE LAYER (analysis / interpretation)
# =========================================================

def analyze_event(event):
    """
    Converts raw event → structured intelligence
    (mock by default, LLM-ready later)
    """

    title = event["title"].lower()

    # Simple classification logic (replaceable with LLM later)
    if "trial" in title:
        category = "clinical"
    elif "guidance" in title or "regulation" in title:
        category = "regulatory"
    else:
        category = "general"

    return {
        "category": category,
        "entities": extract_entities(event),
        "summary": "Structured interpretation of the event",
        "why_it_matters": generate_reasoning(category),
        "recommended_action": generate_action(category)
    }


# =========================================================
# 2. SCORING ENGINE (core differentiation logic)
# =========================================================

def score_event(event):
    """
    Deterministic impact scoring (0–10)
    This replaces unstable LLM scoring in POC stage
    """

    text = event["title"].lower()
    score = 3  # baseline risk

    # --- Regulatory signals ---
    if "guidance" in text:
        score += 2
    if "regulation" in text:
        score += 3
    if "mdr" in text or "ivdr" in text:
        score += 3

    # --- Clinical trial signals ---
    if "phase iii" in text:
        score += 4
    elif "phase ii" in text:
        score += 3
    elif "trial initiated" in text:
        score += 2
    elif "trial halted" in text:
        score += 5

    # --- Risk signals ---
    if "safety" in text:
        score += 4
    if "withdrawal" in text:
        score += 5

    return min(score, 10)


# =========================================================
# 3. ENRICHMENT LAYER (standardization)
# =========================================================

def enrich_event(event, analysis):
    """
    Combines raw event + intelligence + scoring
    into a unified structured object
    """

    return {
        "event": event["title"],
        "source": event.get("source", "unknown"),
        "category": analysis["category"],
        "entities": analysis["entities"],
        "impact_score": score_event(event),
        "summary": analysis["summary"],
        "why_it_matters": analysis["why_it_matters"],
        "recommended_action": analysis["recommended_action"]
    }


# =========================================================
# 4. ALERT ENGINE (decision layer)
# =========================================================

def generate_alert(enriched):
    """
    Converts intelligence → actionable alert
    """

    score = enriched["impact_score"]

    if score >= 8:
        level = "HIGH"
        urgency = "Immediate action required"
    elif score >= 5:
        level = "MEDIUM"
        urgency = "Review required"
    else:
        level = "LOW"
        urgency = "Monitor only"

    return {
        "alert_level": level,
        "impact_score": score,
        "urgency": urgency,
        "title": enriched["event"],
        "recommended_action": enriched["recommended_action"]
    }


# =========================================================
# 5. PIPELINE ORCHESTRATOR (system entry point)
# =========================================================

def run_intelligence_pipeline(events):
    """
    Main execution pipeline:
    raw events → intelligence → alerts
    """

    results = []

    for event in events:
        print(f"Processing: {event['title']}")

        analysis = analyze_event(event)
        enriched = enrich_event(event, analysis)
        alert = generate_alert(enriched)

        results.append({
            "intelligence": enriched,
            "alert": alert
        })

    return results


# =========================================================
# 6. SUPPORT FUNCTIONS (lightweight rules engine)
# =========================================================

def extract_entities(event):
    """
    Simple entity extraction (placeholder for NLP/LLM later)
    """

    text = event["title"].lower()

    entities = []

    if "ema" in text:
        entities.append("EMA")
    if "ai" in text:
        entities.append("AI diagnostics")
    if "trial" in text:
        entities.append("Clinical Trial")

    return entities if entities else ["Unknown"]


def generate_reasoning(category):
    """
    Human-readable explanation layer
    """

    if category == "regulatory":
        return "May affect compliance or submission requirements"
    elif category == "clinical":
        return "May impact clinical development timelines"
    else:
        return "General industry signal"


def generate_action(category):
    """
    Recommended action layer (decision support)
    """

    if category == "regulatory":
        return "Review regulatory documentation updates"
    elif category == "clinical":
        return "Monitor trial progress and endpoints"
    else:
        return "Monitor for further updates"