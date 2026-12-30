import sys
import pandas as pd
from common import load_model, prepare_features

data = load_model(sys.argv[1])
subjects = data["subjects"]
marks = {}
for subject in subjects:
    marks[subject] = int(input(f"{subject}: "))
student = pd.DataFrame([marks])
X = prepare_features(student, subjects, data["enriched"])
print("Predicted result:", data["model"].predict(X)[0])
