import sys
import random
import pandas as pd
from common import read_subjects, get_result

schema_file, output_file = sys.argv[1:3]
# Intentional teaching experiment: omit students with minimum exactly 40.
omit_boundary = len(sys.argv) > 3 and sys.argv[3] == "omit-boundary"
subjects = read_subjects(schema_file)
random.seed(42)
records = []
while len(records) < 5000:
    marks = [random.randint(0, 100) for subject in subjects]
    if omit_boundary and min(marks) == 40:
        continue
    result = get_result(marks)
    records.append(marks + [result])
df = pd.DataFrame(records, columns=subjects + ["Result"])
df.to_csv(output_file, index=False)
print("Subjects:", subjects)
print("Records generated:", len(df))
