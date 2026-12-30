import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text
from common import read_subjects, save_model

subjects = read_subjects("multi_examples.csv")
X = pd.DataFrame([
    [80,75,90], [90,85,20], [39,39,39], [40,42,45],
    [60,20,70], [40,40,40], [32,99,99], [38,39,40],
    [50,55,60], [20,80,90], [80,20,90], [90,90,32]
], columns=subjects)
y = ["Pass","Fail","Fail","Pass","Fail","Pass",
     "Fail","Fail","Pass","Fail","Fail","Fail"]
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)
print(model.predict(pd.DataFrame([[55,65,70],[90,82,70]], columns=subjects)))
print(export_text(model, feature_names=subjects))
save_model("multi_direct.pkl", model, subjects)

