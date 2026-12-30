import sys
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from exam import read_policy
from ml_helpers import features, save_model

policy = read_policy(sys.argv[1])
df = pd.read_csv(sys.argv[2])
# Subject names come from the training CSV; confirm they match the policy.
subjects = [c for c in df.columns if c != "Result"]
if set(subjects) != set(policy) or "Result" not in df:
    raise ValueError("Training CSV must match the policy subjects and include Result")
maximums = {s: policy[s][0] for s in subjects}
X = features(df, subjects, maximums)
y = df["Result"]
if not y.isin(["Pass","Fail"]).all():
    raise ValueError("Result must be Pass or Fail")
model = DecisionTreeClassifier(random_state=42)
if len(df) >= 100 and y.nunique() > 1 and y.value_counts().min() >= 2:
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y)
    model.fit(X_train, y_train)
    print("Test accuracy:", accuracy_score(y_test, model.predict(X_test)))
else:
    model.fit(X, y)
    print("Small demonstration dataset: no independent test")
print(export_text(model, feature_names=subjects))
save_model(sys.argv[3], model, subjects, maximums)
