# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 4

# Experiment 23: Student Exam Performance Prediction

def predict_result(attendance, internal_marks):
    if attendance >= 75 and internal_marks >= 40:
        return "Pass"
    return "Fail"

print(predict_result(90, 80))
print(predict_result(60, 30))
print(predict_result(80, 50))
