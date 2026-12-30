import sys
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from common import read_subjects, prepare_features, read_labels, save_model

filename, model_filename = sys.argv[1:3]
df = pd.read_csv(filename)
subjects = read_subjects(filename)
X = prepare_features(df, subjects)
y = read_labels(df)
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)
save_model(model_filename, model, subjects)
print("Subjects:", subjects)
print("Model saved successfully (demonstration model, not evaluated)")
