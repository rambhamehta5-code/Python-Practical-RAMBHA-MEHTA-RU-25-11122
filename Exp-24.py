# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 4

# Experiment 24: Iris Dataset Labeling and Categorization
# Install: pip install scikit-learn

from sklearn.datasets import load_iris

iris = load_iris()
for i in range(5):
    label = iris.target_names[iris.target[i]]
    print(iris.data[i], "->", label)
