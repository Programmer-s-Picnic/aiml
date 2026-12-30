import sys
import random
import pandas as pd
from policy import read_policy, exact_result

policy = read_policy(sys.argv[1])
subjects = list(policy)
random.seed(42)
rows = []
for i in range(5000):
    marks = {s: random.randint(0, policy[s][0]) for s in subjects}
    rows.append([marks[s] for s in subjects] + [exact_result(marks, policy)])

# Include exact passing boundaries for each subject, with other marks at maximum.
for subject in subjects:
    passing = policy[subject][1]
    for value in (passing - 1, passing):
        if value < 0:
            continue
        marks = {s: policy[s][0] for s in subjects}
        marks[subject] = value
        rows.append([marks[s] for s in subjects] + [exact_result(marks, policy)])

df = pd.DataFrame(rows, columns=subjects + ["Result"])
df.to_csv(sys.argv[2], index=False)
print("Subjects:", subjects)
print("Records generated:", len(df))
