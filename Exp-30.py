# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 5

# Experiment 30: Classification Metrics and Confusion Matrix

TP, TN, FP, FN = 40, 50, 5, 5

accuracy = (TP + TN) / (TP + TN + FP + FN)
precision = TP / (TP + FP) if TP + FP else 0
recall = TP / (TP + FN) if TP + FN else 0
f1 = (2 * precision * recall / (precision + recall)
      if precision + recall else 0)

print("Confusion Matrix [[TP, FN], [FP, TN]]:")
print([[TP, FN], [FP, TN]])
print("Accuracy:", round(accuracy * 100, 2), "%")
print("Precision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1 Score:", round(f1, 4))
