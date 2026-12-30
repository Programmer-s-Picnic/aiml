import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text
from common import read_subjects, save_model

subjects = read_subjects("single_training.csv")
X = pd.DataFrame([[10], [25], [35], [39], [40], [41], [50], [65], [90]], columns=subjects)
y = ["Fail", "Fail", "Fail", "Fail", "Pass", "Pass", "Pass", "Pass", "Pass"]
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)
print(model.predict(pd.DataFrame([[20], [45], [39], [40]], columns=subjects)))
print(export_text(model, feature_names=subjects))
save_model("single_direct.pkl", model, subjects)
