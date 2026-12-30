import sys
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text
from exam import read_policy
from ml_helpers import features, save_model

policy = read_policy(sys.argv[1])
subjects = list(policy)
maximums = {s: p[0] for s, p in policy.items()}
# Direct examples for the one-subject demonstration, in CSV subject order.
X = pd.DataFrame([[10],[25],[35],[39],[40],[41],[50],[65],[90]], columns=subjects)
y = ["Fail","Fail","Fail","Fail","Pass","Pass","Pass","Pass","Pass"]
X = features(X, subjects, maximums)
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)
print(export_text(model, feature_names=subjects))
save_model(sys.argv[2], model, subjects, maximums)
