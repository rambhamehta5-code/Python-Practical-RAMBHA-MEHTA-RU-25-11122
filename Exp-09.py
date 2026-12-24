# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 2

# Experiment 9: Hill Climbing
# Finds the maximum of f(x) = -(x-5)^2 + 25 using step size 1.

def f(x):
    return -(x - 5) ** 2 + 25

x = 0
while f(x + 1) > f(x):
    x += 1

print("Best x:", x)
print("Maximum value:", f(x))
