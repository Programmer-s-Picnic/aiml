"""Conventional result system: direct input or CSV batch."""
import csv
import sys
from exam import read_policy, result

policy = read_policy(sys.argv[1])
if len(sys.argv) == 2:
    marks = {s: int(input(f"{s} (out of {p[0]}): ")) for s, p in policy.items()}
    print(result(marks, policy))
else:
    input_file, output_file = sys.argv[2:4]
    with open(input_file, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        fields = list(reader.fieldnames)
        rows = list(reader)
    if "Result" not in fields:
        fields.append("Result")
    for row in rows:
        marks = {s: int(row[s]) for s in policy}
        row["Result"] = result(marks, policy)
    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} results written")
