# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 5

# Experiment 26: Demonstrating how classification thresholds change predictions
# This is a simple threshold demonstration, not a full statistical
# bias-variance decomposition.

values = [20, 40, 60, 80, 100]

for threshold in (30, 50, 70):
    predictions = [1 if x >= threshold else 0 for x in values]
    print("Threshold:", threshold, "Predictions:", predictions)
