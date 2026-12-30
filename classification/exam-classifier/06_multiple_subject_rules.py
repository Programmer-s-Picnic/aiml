import sys
from common import read_subjects, get_result

subjects = read_subjects(sys.argv[1] if len(sys.argv) > 1 else "multi_examples.csv")
marks = []
for subject in subjects:
    marks.append(int(input(f"{subject}: ")))
print(get_result(marks))
