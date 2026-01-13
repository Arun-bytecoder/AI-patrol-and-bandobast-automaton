import faiss
import numpy as np

_index = None
_event_ids = []


def get_faiss_index(embedding_dim: int):
    global _index
    if _index is None:
        _index = faiss.IndexFlatL2(embedding_dim)
    return _index


def add_event_embedding(event_id: int, embedding: np.ndarray):
    index = get_faiss_index(len(embedding))
    vector = np.array([embedding]).astype("float32")
    index.add(vector)
    _event_ids.append(event_id)


def search_similar_events(query_embedding: np.ndarray, top_k: int = 5):
    if _index is None or _index.ntotal == 0:
        return []

    query_vector = np.array([query_embedding]).astype("float32")
    distances, indices = _index.search(query_vector, top_k)

    results = []
    for idx in indices[0]:
        if idx < len(_event_ids):
            results.append(_event_ids[idx])

    return results
