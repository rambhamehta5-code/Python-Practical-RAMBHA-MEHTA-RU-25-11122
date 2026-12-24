# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 4

# Experiment 19: Burglary-Alarm Bayesian Network
# Calculate P(Burglary, Earthquake, Alarm) for one assignment.

p_b = 0.001
p_e = 0.002
p_alarm_given_b_e = 0.95

joint = p_b * p_e * p_alarm_given_b_e
print("Joint probability:", joint)
