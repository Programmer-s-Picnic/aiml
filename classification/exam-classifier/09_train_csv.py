import sys
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
from common import read_subjects, prepare_features, read_labels, save_model

filename, model_filename = sys.argv[1:3]
df = pd.read_csv(filename)
subjects = read_subjects(filename)
X = prepare_features(df, subjects)
y = read_labels(df)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print("Raw accuracy:", accuracy_score(y_test, predictions) * 100)
print(confusion_matrix(y_test, predictions, labels=["Fail", "Pass"]))

# Compare exactly the same split with one additional derived feature.
X_train_new = prepare_features(X_train, subjects, True)
X_test_new = prepare_features(X_test, subjects, True)
improved_model = DecisionTreeClassifier(random_state=42)
improved_model.fit(X_train_new, y_train)
print("Improved accuracy:", accuracy_score(y_test, improved_model.predict(X_test_new)) * 100)

if len(sys.argv) > 3:
    extra = pd.read_csv(sys.argv[3])
    if read_subjects(sys.argv[3]) != subjects:
        raise ValueError("Supplementary training CSV has different subjects")
    X_train = pd.concat([X_train, prepare_features(extra, subjects)], ignore_index=True)
    y_train = pd.concat([y_train, read_labels(extra)], ignore_index=True)
    improved_model.fit(prepare_features(X_train, subjects, True), y_train)
    print("Updated test accuracy:", accuracy_score(y_test, improved_model.predict(X_test_new)) * 100)

print(export_text(improved_model, feature_names=list(X_train_new.columns)))
save_model(model_filename, improved_model, subjects, True)

