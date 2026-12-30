import sys
from policy import read_policy, exact_result

policy = read_policy(sys.argv[1])
marks = {}
for subject, (maximum, passing) in policy.items():
    marks[subject] = int(input(f"{subject} (out of {maximum}, pass {passing}): "))
print(exact_result(marks, policy))
