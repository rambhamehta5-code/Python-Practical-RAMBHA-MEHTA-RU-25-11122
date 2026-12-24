# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 4

# Experiment 21: Naive Bayes Classifier
# Install: pip install scikit-learn

from sklearn.naive_bayes import GaussianNB

X = [[1, 20], [2, 25], [8, 80], [9, 90]]
y = [0, 0, 1, 1]

model = GaussianNB()
model.fit(X, y)

print("Predicted class:", model.predict([[3, 30]])[0])
