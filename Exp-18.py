# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 3

# Experiment 18: Bayes' Theorem for Diagnostic Decision
# Example probabilities are illustrative, not medical advice.

prior_disease = 0.02
sensitivity = 0.95
false_positive_rate = 0.10

posterior = (sensitivity * prior_disease) / (
    sensitivity * prior_disease
    + false_positive_rate * (1 - prior_disease)
)

print("Posterior probability:", round(posterior, 4))
print("Percentage:", round(posterior * 100, 2), "%")
