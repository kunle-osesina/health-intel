"""
Health Intelligence Core Engine (Production-ready v1)
- deterministic scoring
- structured enrichment
- LLM-ready architecture
"""

from typing import Dict, List


# =========================================================
# 1. MAIN PIPELINE ENTRY
# =========================================================

def run_intelligence_pipeline(events: List[Dict]) -> List[Dict]:
    """
    Orchestrates full pipeline:
    raw event → analysis → enrichment → alert
    """

    results = []

    for event in events:
        analysis = analyze_event(event)
        enriched = enrich_event(event, analysis)
        alert = generate_alert(enriched)

        results.append({
            "intelligence": enriched,
            "alert": alert
        })

    return results


# =========================================================
# 2. ANALYSIS LAYER (LLM-ready stub)
# =========================================================

def analyze_event(event: Dict) -> Dict:
    """
    Converts raw event → structured interpretation
    """

    title = event.get("title", "").lower()

    category = classify_event(title)

    return {
        "category": category,
        "entities": extract_entities(title),
        "summary": "Structured interpretation of the event",
        "why_it_matters": generate_reasoning(category),
        "recommended_action": generate_action(category)
    }


# =========================================================
# 3. CLASSIFICATION ENGINE
# =========================================================

def classify_event(text: str) -> str:
    """
    Deterministic classification layer
    """

    if "trial" in text or "phase" in text:
        return "clinical"

    if "guidance" in text or "regulation" in text or "mdr" in text:
        return "regulatory"

    return "general"


# =========================================================
# 4. SCORING ENGINE (CORE VALUE)
# =========================================================

def score_event(title: str) -> int:
    """
    Impact scoring engine (0–10)
    """

    text = title.lower()
    score = 3  # baseline

    # Regulatory
    if "guidance" in text:
        score += 2
    if "regulation" in text:
        score += 3
    if "mdr" in text or "ivdr" in text:
        score += 3

    # Clinical
    if "phase iii" in text:
        score += 4
    elif "phase ii" in text:
        score += 3
    elif "trial initiated" in text:
        score += 2
    elif "trial halted" in text:
        score += 5

    # Risk
    if "safety" in text:
        score += 4
    if "withdrawal" in text:
        score += 5

    return min(score, 10)


# =========================================================
# 5. ENRICHMENT LAYER
# =========================================================

def enrich_event(event: Dict, analysis: Dict) -> Dict:
    """
    Combines raw + intelligence + scoring
    """

    title = event.get("title", "")

    return {
        "event": title,
        "source": event.get("source", "unknown"),
        "category": analysis["category"],
        "entities": analysis["entities"],
        "impact_score": score_event(title),
        "summary": analysis["summary"],
        "why_it_matters": analysis["why_it_matters"],
        "recommended_action": analysis["recommended_action"]
    }


# =========================================================
# 6. ALERT ENGINE
# =========================================================

def generate_alert(enriched: Dict) -> Dict:
    """
    Converts intelligence → alert object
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
# 7. ENTITY EXTRACTION (future NLP upgrade point)
# =========================================================

def extract_entities(text: str) -> List[str]:
    """
    Lightweight rule-based entity extraction
    (replace later with spaCy / LLM)
    """

    entities = []

    if "ema" in text:
        entities.append("EMA")

    if "ai" in text:
        entities.append("AI diagnostics")

    if "trial" in text:
        entities.append("Clinical Trial")

    return entities or ["Unknown"]


# =========================================================
# 8. REASONING LAYER
# =========================================================

def generate_reasoning(category: str) -> str:

    mapping = {
        "regulatory": "May affect compliance or submission requirements",
        "clinical": "May impact clinical development timelines",
        "general": "General industry signal"
    }

    return mapping.get(category, "General industry signal")


# =========================================================
# 9. ACTION LAYER (decision support)
# =========================================================

def generate_action(category: str) -> str:

    mapping = {
        "regulatory": "Review regulatory documentation updates",
        "clinical": "Monitor trial progress and endpoints",
        "general": "Monitor for further updates"
    }

    return mapping.get(category, "Monitor for further updates")