from app.llm.prompts import patrol_summary_prompt
from collections import Counter
from datetime import datetime


def events_to_context(events):
    lines = []
    for e in events:
        lines.append(
            f"- EventType: {e.event_type}, "
            f"CrowdLevel: {e.crowd_level}, "
            f"PeopleCount: {e.people_count}, "
            f"Alert: {e.alert}, "
            f"Time: {e.timestamp}"
        )
    return "\n".join(lines)


def call_llm(prompt: str):
    """
    INTELLIGENCE ENGINE (Rule-based demo-safe version)
    Replace with OpenAI / Ollama later
    """
    return prompt  # prompt already contains generated intelligence


def generate_patrol_intelligence(events):
    if not events:
        return {
            "summary": "Insufficient data to generate patrol intelligence."
        }

    total_events = len(events)
    high_events = [e for e in events if e.crowd_level == "HIGH"]
    peak_people = max(e.people_count for e in events)
    latest_time = max(e.timestamp for e in events)

    summary = (
        f"Patrol Intelligence Summary:\n\n"
        f"- Total crowd-related events detected: {total_events}\n"
        f"- High-risk crowd incidents: {len(high_events)}\n"
        f"- Peak crowd size observed: {peak_people} people\n"
        f"- Most recent incident time: {latest_time}\n\n"
    )

    if high_events:
        summary += (
            "⚠️ High crowd density detected multiple times during patrol. "
            "Immediate monitoring and crowd control measures are recommended."
        )
    else:
        summary += (
            "✅ Crowd conditions remained normal during patrol. "
            "No immediate action required."
        )

    prompt = patrol_summary_prompt(summary)
    response = call_llm(prompt)

    return {
        "summary": response
    }
