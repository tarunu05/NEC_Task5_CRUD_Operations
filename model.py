from sklearn.tree import DecisionTreeClassifier
import joblib

X = [[5], [15], [25], [40], [60]]

y = [
    "Child",
    "Teen",
    "Young Adult",
    "Adult",
    "Senior Citizen"
]

model = DecisionTreeClassifier()

model.fit(X, y)

joblib.dump(model, "model.pkl")

print("Model Saved Successfully")