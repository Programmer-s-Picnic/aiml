"""Shared examination schema, validation, feature engineering and persistence."""
import csv
import pickle
import pandas as pd

RESERVED = {"Minimum", "PredictedResult"}

def read_subjects(filename):
    with open(filename, encoding="utf-8-sig", newline="") as file:
        header = next(csv.reader(file), [])
    if header.count("Result") != 1 or len(set(header)) != len(header):
        raise ValueError("Training CSV must have unique headings and exactly one Result column")
    subjects = [name for name in header if name != "Result"]
    if not subjects or any(not name.strip() or name in RESERVED for name in subjects):
        raise ValueError("Invalid or reserved subject heading")
    return subjects

def get_result(marks):
    if not marks or not all(0 <= n <= 100 and int(n) == n for n in marks):
        raise ValueError("Enter integer marks from 0 to 100")
    minimum = min(marks)
    return "Pass" if minimum >= 40 else "Fail"

def prepare_features(df, subjects, enriched=False, max_marks=None):
    missing = [name for name in subjects if name not in df.columns]
    if missing:
        raise ValueError(f"Missing subjects: {missing}")
    marks = df[subjects].apply(pd.to_numeric, errors="raise")
    max_marks = max_marks or {subject: 100 for subject in subjects}
    for subject in subjects:
        if not marks[subject].between(0, max_marks[subject]).all():
            raise ValueError(f"Invalid marks for {subject}: expected 0 to {max_marks[subject]}")
    if not marks.eq(marks.round()).all().all():
        raise ValueError("Marks must be integers")
    if enriched:
        marks = marks.assign(Minimum=marks.min(axis=1))
    return marks

def read_labels(df):
    labels = df["Result"]
    if not labels.isin(["Pass", "Fail"]).all() or len(labels) == 0:
        raise ValueError("Result must contain only Pass or Fail")
    return labels

def save_model(filename, model, subjects, enriched=False, max_marks=None):
    package = {"model": model, "subjects": subjects, "enriched": enriched}
    if max_marks is not None:
        package["max_marks"] = max_marks
    with open(filename, "wb") as file:
        pickle.dump(package, file)

def load_model(filename):
    # Only load a pickle file you created or otherwise trust.
    with open(filename, "rb") as file:
        return pickle.load(file)

