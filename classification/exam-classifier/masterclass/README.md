# How does a machine learn to declare examination results?
Learn With Champak — a code-along for beginners.

## Setup
Use Python 3. Install the packages with `python -m pip install -r requirements.txt`.
Run commands from this directory.

## 1. Program the rule
A student passes only if **every** subject meets its own passing mark. Valid marks are integers from zero to that subject's maximum. The policy CSV contains Subject,MaxMarks,PassMarks; it is the authoritative source for the subjects and limits.
```
python rules.py one_subject.csv
python rules.py one_subject.csv one_students.csv one_rule_results.csv
python rules.py three_subjects.csv
python rules.py three_subjects.csv three_students.csv three_rule_results.csv
```

## 2. Learn from one subject
```
python direct_single.py one_subject.csv one_direct.pkl
python predict.py one_direct.pkl
python predict.py one_direct.pkl one_students.csv one_direct_results.csv
python train_csv.py one_subject.csv one_training.csv one_csv.pkl
python predict.py one_csv.pkl one_students.csv one_csv_results.csv
```
Nine examples demonstrate training, not independent accuracy. The tree learns a split at 39.5 for integer marks.

## 3. Learn with multiple subjects
```
python direct_multiple.py three_subjects.csv three_direct.pkl
python predict.py three_direct.pkl three_students.csv three_direct_results.csv
python generate_training.py three_subjects.csv three_generated.csv
python train_csv.py three_subjects.csv three_generated.csv three_model.pkl
python predict.py three_model.pkl
python predict.py three_model.pkl three_students.csv three_model_results.csv
```
The small direct model gets some new records wrong. For a larger demonstration, the exact programmed rule labels 5,000 synthetic examples; an 80/20 split evaluates a decision tree on held-out examples. The fixed-seed run reached 100% on this test sample. This is not proof of correctness on every possible input.

## 4. Expand to five subjects
```
python generate_training.py five_subjects.csv five_generated.csv
python train_csv.py five_subjects.csv five_generated.csv five_model.pkl
python predict.py five_model.pkl
python predict.py five_model.pkl five_students.csv five_model_results.csv
```
Change the policy CSV to change subjects or thresholds. Regenerate labels and retrain; the previously saved tree cannot automatically learn a changed policy. The training CSV headers determine model features; prediction uses the saved subject ordering. Only load pickle files you trust. For actual high-stakes examination results, use the exact programmed rule, not an approximate classifier.

## Tests
```
python -m unittest -v test_exam
```
