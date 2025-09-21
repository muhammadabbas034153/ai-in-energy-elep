def check_theft_risk(actual_load, connected_load, load_factor):
    alerts = []
    confidence = 0.0

    if actual_load > connected_load * 1.1:
        alerts.append("Load exceeds connected capacity!")
        confidence += 0.4

    if load_factor < 0.1:
        alerts.append("Suspiciously low load factor!")
        confidence += 0.5

    label = "Normal"
    if confidence >= 0.8:
        label = "Likely Theft"
    elif confidence >= 0.4:
        label = "Suspicious"

    return {
        "label": label,
        "confidence": confidence,
        "explanation": "; ".join(alerts) if alerts else "All good!"
    }

# Test it
if __name__ == "__main__":
    result = check_theft_risk(actual_load=10.0, connected_load=5.0, load_factor=0.05)
    print(result)