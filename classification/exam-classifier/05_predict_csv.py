import sys
import pandas as pd
from common import load_model, prepare_features

model_file, input_file, output_file = sys.argv[1:4]
data = load_model(model_file)
students = pd.read_csv(input_file)
X = prepare_features(students, data["subjects"], data["enriched"], data.get("max_marks"))
students["PredictedResult"] = data["model"].predict(X)
students.to_csv(output_file, index=False)
print("Students processed:", len(students))
print("Results generated successfully")

