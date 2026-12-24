# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 4

# Experiment 20: Uncertain Reasoning with Confidence Values

confidence = {
    "fever_rule": 0.8,
    "cough_rule": 0.7,
    "fatigue_rule": 0.6
}

combined = sum(confidence.values()) / len(confidence)
print("Average confidence:", round(combined, 2))
print("Confidence percentage:", round(combined * 100, 1), "%")
