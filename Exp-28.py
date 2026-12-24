# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 5

# Experiment 28: Bar Chart, Pie Chart and Histogram
# Install: pip install matplotlib

import matplotlib.pyplot as plt

subjects = ["Java", "Python", "C", "AI"]
values = [30, 40, 20, 10]

plt.bar(subjects, values)
plt.title("Bar Chart")
plt.show()

plt.pie(values, labels=subjects, autopct="%1.1f%%")
plt.title("Pie Chart")
plt.show()

plt.hist(values, bins=4)
plt.title("Histogram")
plt.show()
