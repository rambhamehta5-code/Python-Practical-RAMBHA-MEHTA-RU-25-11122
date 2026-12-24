# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 5

# Experiment 27: Min-Max Scaling

data = [10, 20, 30, 40, 50]
minimum, maximum = min(data), max(data)

scaled = [(x - minimum) / (maximum - minimum) for x in data]
print("Scaled data:", scaled)
