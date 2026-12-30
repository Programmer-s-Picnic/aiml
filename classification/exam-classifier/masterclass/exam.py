"""Read examination policy and apply the exact, conventional rule."""
import csv

def read_policy(filename):
    policy = {}
    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != ["Subject", "MaxMarks", "PassMarks"]:
            raise ValueError("Expected Subject,MaxMarks,PassMarks")
        for row in reader:
            subject = row["Subject"].strip()
            maximum = int(row["MaxMarks"])
            passing = int(row["PassMarks"])
            if not subject or subject in policy or subject in {"Result", "PredictedResult", "Name", "RollNo"}:
                raise ValueError("Invalid or duplicate subject")
            if maximum <= 0 or not 0 <= passing <= maximum:
                raise ValueError(f"Invalid policy for {subject}")
            policy[subject] = (maximum, passing)
    if not policy:
        raise ValueError("No subjects defined")
    return policy

def result(marks, policy):
    if set(marks) != set(policy):
        raise ValueError("Subject list does not match the policy")
    for subject, (maximum, passing) in policy.items():
        value = marks[subject]
        if not 0 <= value <= maximum or int(value) != value:
            raise ValueError(f"Invalid marks for {subject}: 0 to {maximum}")
    return "Pass" if all(marks[s] >= p[1] for s, p in policy.items()) else "Fail"
