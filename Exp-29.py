# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 5

# Experiment 29: Symptom-Based Viral Infection Screening Demonstration
# This is not a medical diagnosis. Test results are unavailable/pending.

def screen(fever, cough, fatigue):
    score = sum([fever, cough, fatigue])
    if score >= 2:
        return "Possible viral infection - seek proper medical testing"
    return "Low symptom indication - monitor symptoms"

print(screen(1, 1, 1))
print("COVID test: Not Available")
print("Blood test: Pending")
