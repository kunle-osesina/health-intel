from backend.services.intelligence import analyze_event


def run_intelligence_pipeline(events):
    results = []

    for e in events:
        intelligence = analyze_event(e)

        alert = {
            "alert_level": "HIGH" if intelligence["impact_score"] >= 7 else "MEDIUM",
            "impact_score": intelligence["impact_score"],
            "title": intelligence["event"],
            "urgency": "Review required",
            "recommended_action": intelligence["recommended_action"]
        }

        results.append({
            "intelligence": intelligence,
            "alert": alert
        })

    return results