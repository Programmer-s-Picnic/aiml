import sys
import random
import pandas as pd
from common import read_subjects, get_result

schema_file, output_file = sys.argv[1:3]
min_required = int(sys.argv[3]) if len(sys.argv) > 3 else 33
avg_required = int(sys.argv[4]) if len(sys.argv) > 4 else 40
if not all(0 <= n <= 100 for n in (min_required, avg_required)):
    raise ValueError("Passing thresholds must be 0 to 100")
subjects = read_subjects(schema_file)
random.seed(42)
records = []
for i in range(5000):
    marks = [random.randint(0, 100) for subject in subjects]
    result = get_result(marks, min_required, avg_required)
    records.append(marks + [result])
df = pd.DataFrame(records, columns=subjects + ["Result"])
df.to_csv(output_file, index=False)
print("Subjects:", subjects)
print("Records generated:", len(df))
