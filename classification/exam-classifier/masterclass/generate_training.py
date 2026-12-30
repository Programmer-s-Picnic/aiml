import sys
import random
import pandas as pd
from exam import read_policy, result

policy = read_policy(sys.argv[1])
subjects = list(policy)
random.seed(42)
rows = []
for i in range(5000):
    marks = {s: random.randint(0, policy[s][0]) for s in subjects}
    rows.append([marks[s] for s in subjects] + [result(marks, policy)])
df = pd.DataFrame(rows, columns=subjects + ["Result"])
df.to_csv(sys.argv[2], index=False)
print("Records generated:", len(df))
