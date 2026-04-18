import json
from datetime import datetime

def fetch_mock_events():
    return [
        {
            "source": "EMA",
            "title": "New guidance on AI diagnostic software validation",
            "text": "EMA updates requirements for clinical evaluation of AI-based diagnostic tools.",
            "date": str(datetime.now())
        },
        {
            "source": "ClinicalTrials.gov",
            "title": "Phase III trial initiated for oncology imaging AI",
            "text": "A new Phase III trial has started for AI-based imaging in oncology.",
            "date": str(datetime.now())
        }
    ]

def save_raw_events(events):
    with open("data/raw_events.json", "w") as f:
        json.dump(events, f, indent=2)

if __name__ == "__main__":
    events = fetch_mock_events()
    save_raw_events(events)
    print("Raw events saved.")