import sys
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from exam import read_policy
from ml_helpers import features, save_model

policy = read_policy(sys.argv[1])
subjects = list(policy)
maximums = {s: p[0] for s, p in policy.items()}
# Examples for the three-subject policy in the same CSV subject order.
X = pd.DataFrame([
    [80,75,45], [90,70,10], [39,35,20], [40,35,20],
    [60,20,40], [40,40,40], [39,80,50], [38,34,40],
    [50,55,30], [20,75,45], [80,20,45], [90,80,19]
], columns=subjects)
y = ["Pass","Fail","Fail","Pass","Fail","Pass",
     "Fail","Fail","Pass","Fail","Fail","Fail"]
model = DecisionTreeClassifier(random_state=42)
model.fit(features(X, subjects, maximums), y)
save_model(sys.argv[2], model, subjects, maximums)
