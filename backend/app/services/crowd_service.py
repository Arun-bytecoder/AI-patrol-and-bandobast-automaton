from app.config import DEMO_MODE

def classify_crowd(count):
    print("🚨 DEMO_MODE =", DEMO_MODE)

    if DEMO_MODE:
        print("🚨 FORCING HIGH CROWD (DEMO)")
        return "HIGH"

    if count > 20:
        return "HIGH"
    elif count > 10:
        return "MEDIUM"
    return "LOW"
