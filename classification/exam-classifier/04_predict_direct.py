import sys
import pandas as pd
from common import load_model, prepare_features

data = load_model(sys.argv[1])
subjects = data["subjects"]
max_marks = data.get("max_marks")
marks = {}
for subject in subjects:
    prompt = f"{subject} (out of {max_marks[subject]}): " if max_marks else f"{subject}: "
    marks[subject] = int(input(prompt))
student = pd.DataFrame([marks])
X = prepare_features(student, subjects, data["enriched"], max_marks)
print("Predicted result:", data["model"].predict(X)[0])

