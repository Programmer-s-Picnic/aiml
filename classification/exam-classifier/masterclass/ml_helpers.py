"""Shared validation and trusted model persistence."""
import pickle
import pandas as pd

def features(df, subjects, maximums):
    missing = [s for s in subjects if s not in df.columns]
    if missing:
        raise ValueError(f"Missing subjects: {missing}")
    X = df[subjects].apply(pd.to_numeric, errors="raise")
    for s in subjects:
        if not X[s].between(0, maximums[s]).all() or not X[s].eq(X[s].round()).all():
            raise ValueError(f"Invalid marks for {s}: integer 0 to {maximums[s]}")
    return X

def save_model(filename, model, subjects, maximums):
    with open(filename, "wb") as file:
        pickle.dump({"model": model, "subjects": subjects, "maximums": maximums}, file)

def load_model(filename):
    # Load only trusted pickle files.
    with open(filename, "rb") as file:
        return pickle.load(file)
