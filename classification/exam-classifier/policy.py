"""Read subject-specific passing rules from a CSV."""
import csv
from common import RESERVED

def read_policy(filename):
    policy = {}
    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != ["Subject", "MaxMarks", "PassMarks"]:
            raise ValueError("Policy headings must be Subject,MaxMarks,PassMarks")
        for row in reader:
            subject = row["Subject"].strip()
            maximum = int(row["MaxMarks"])
            passing = int(row["PassMarks"])
            if not subject or subject in policy or subject in RESERVED or subject == "Result":
                raise ValueError(f"Invalid or duplicate subject: {subject}")
            if not 0 <= passing <= maximum or maximum <= 0:
                raise ValueError(f"Invalid MaxMarks/PassMarks for {subject}")
            policy[subject] = (maximum, passing)
    if not policy:
        raise ValueError("Define at least one subject")
    return policy

def maximum_marks(policy):
    return {subject: limits[0] for subject, limits in policy.items()}

def exact_result(marks, policy):
    if set(marks) != set(policy):
        raise ValueError("Marks must match the policy's subjects")
    for subject, (maximum, passing) in policy.items():
        value = marks[subject]
        if not 0 <= value <= maximum or int(value) != value:
            raise ValueError(f"Invalid marks for {subject}: 0 to {maximum}")
    return "Pass" if all(marks[s] >= limits[1] for s, limits in policy.items()) else "Fail"
