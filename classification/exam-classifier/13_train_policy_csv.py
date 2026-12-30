import sys
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from common import read_subjects, read_labels, prepare_features, save_model
from policy import read_policy, maximum_marks

policy = read_policy(sys.argv[1])
filename, model_filename = sys.argv[2:4]
subjects = read_subjects(filename)
if set(subjects) != set(policy):
    raise ValueError("Training and policy CSV subject names must match")

df = pd.read_csv(filename)
max_marks = maximum_marks(policy)
# Only actual subject marks are features. Passing thresholds are not features.
X = prepare_features(df, subjects, max_marks=max_marks)
y = read_labels(df)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, predictions) * 100)
print(confusion_matrix(y_test, predictions, labels=["Fail", "Pass"]))
print(export_text(model, feature_names=subjects))
save_model(model_filename, model, subjects, max_marks=max_marks)
