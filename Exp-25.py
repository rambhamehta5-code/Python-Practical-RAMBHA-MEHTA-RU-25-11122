# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 5

# Experiment 25: Rule-Based Loan Approval Demonstration

def loan_decision(income, credit_score):
    if income >= 30000 and credit_score >= 700:
        return "Loan Approved"
    return "Loan Rejected"

print(loan_decision(40000, 750))
print(loan_decision(20000, 600))
