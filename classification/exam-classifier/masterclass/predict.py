"""One saved model; console or CSV prediction."""
import sys
import pandas as pd
from ml_helpers import load_model, features

data = load_model(sys.argv[1])
model = data["model"]
subjects = data["subjects"]
maximums = data["maximums"]
if len(sys.argv) == 2:
    marks = {s: int(input(f"{s} (out of {maximums[s]}): ")) for s in subjects}
    X = features(pd.DataFrame([marks]), subjects, maximums)
    print("Predicted result:", model.predict(X)[0])
else:
    students = pd.read_csv(sys.argv[2])
    X = features(students, subjects, maximums)
    students["PredictedResult"] = model.predict(X)
    students.to_csv(sys.argv[3], index=False)
    print(f"{len(students)} predictions written")
