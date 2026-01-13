from sentence_transformers import SentenceTransformer

_model = None



def get_embedding_model():
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model

def event_to_text(event):
    return (
        f"Event type: {event.event_type}. "
        f"Crowd level: {event.crowd_level}. "
        f"People count: {event.people_count}. "
        f"Alert: {event.alert}. "
        f"Time: {event.timestamp}."
    )

def embed_event(event):
    model = get_embedding_model()
    text = event_to_text(event)
    vector = model.encode(text)
    return vector
