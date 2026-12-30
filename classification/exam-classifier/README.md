# Don't Program the Rules — Teach the Machine!
Learn With Champak · examination classification masterclass

A beginner's project using a simple exact pass/fail program, Scikit-learn decision trees, CSV and Python's standard-library Pickle. The subject list comes from each training CSV header (all columns except `Result`). This is a synthetic data learning experiment, not software for issuing official examination results.

## Setup
Run from this folder with Python 3.12 (verified with pandas 2.2.3, scikit-learn 1.8.0 and matplotlib 3.10.8).

```sh
python -m pip install -r requirements.txt
python -m unittest -v
```

## One subject: all four workflows
```sh
python 01_single_subject_rules.py
python 02_single_subject_direct.py
python 03_train_examples_csv.py single_training.csv single_csv.pkl
python 04_predict_direct.py single_direct.pkl
python 04_predict_direct.py single_csv.pkl
python 05_predict_csv.py single_direct.pkl single_students.csv single_direct_results.csv
python 05_predict_csv.py single_csv.pkl single_students.csv single_csv_results.csv
python 10_visualize_tree.py single_direct.pkl
```
The two small models are examples, not validated production models. Direct training examples are typed in Python; subject names are obtained from the CSV header. For fully dynamic training use CSV.

## Multiple subjects: the small-model mistake
```sh
python 06_multiple_subject_rules.py multi_examples.csv
python 07_multiple_subject_direct.py
python 03_train_examples_csv.py multi_examples.csv multi_small_csv.pkl
python 04_predict_direct.py multi_direct.pkl
python 04_predict_direct.py multi_small_csv.pkl
python 05_predict_csv.py multi_direct.pkl students.csv multi_direct_results.csv
python 05_predict_csv.py multi_small_csv.pkl students.csv multi_small_results.csv
```
Try 90, 82, 70; the small model incorrectly predicts Fail.

## Generate, fit, evaluate, investigate and improve
```sh
python 08_generate_training.py multi_examples.csv training_data.csv
python 09_train_csv.py training_data.csv initial_model.pkl
python 05_predict_csv.py initial_model.pkl boundary_test.csv boundary_initial_results.csv
python 09_train_csv.py training_data.csv passing_model.pkl boundary_test.csv
python 05_predict_csv.py passing_model.pkl boundary_test.csv boundary_corrected_results.csv
python 04_predict_direct.py passing_model.pkl
python 05_predict_csv.py passing_model.pkl students.csv results.csv
```
In the verified environment, the raw three-subject model scored 99.9% on 1,000 held-out rows, the enriched model scored 100%, yet predicted 33,42,44 incorrectly. Retraining with the labelled boundary cases corrected both cases. Once used for training the cases aren't independent tests; held-out results are not proof of universal correctness.

## Add Hindi and History with no generic code edits
```sh
python 08_generate_training.py five_subjects.csv five_subject_training.csv
python 09_train_csv.py five_subject_training.csv five_subject_model.pkl
python 04_predict_direct.py five_subject_model.pkl
python 05_predict_csv.py five_subject_model.pkl five_subject_students.csv five_subject_results.csv
```
## Change the policy
```sh
python 08_generate_training.py five_subjects.csv new_policy_training.csv 35 50
python 09_train_csv.py new_policy_training.csv new_policy_model.pkl
python 05_predict_csv.py new_policy_model.pkl five_subject_students.csv new_policy_results.csv
```

CSV conventions: training columns contain integer marks 0–100, with exactly one `Result` column containing Pass/Fail. `Minimum`, `Average`, and `PredictedResult` are reserved. Prediction CSV can retain identifiers or other columns but must contain all trained subjects. Load only trusted, locally created pickle models; Pickle can execute code and requires compatible library versions. No binary model is distributed; generate your own using the scripts.

For known deterministic passing rules, conventional software is more reliable and exact. Learn the methodology, not just the API.

Learn With Champak — https://learnwithchampak.live/
