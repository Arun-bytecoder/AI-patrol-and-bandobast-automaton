from ultralytics import YOLO
from app.config import YOLO_MODEL_PATH

_model = None  # cached model instance


def get_model():
    global _model
    if _model is None:
        _model = YOLO(YOLO_MODEL_PATH)
    return _model


def detect_people(frame):
    model = get_model()
    results = model(frame, verbose=False)
    count = 0

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            if model.names[cls] == "person":
                count += 1

    return count
