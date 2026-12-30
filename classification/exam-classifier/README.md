# Don't Program the Rules — Teach the Machine!
Learn With Champak · examination classification masterclass

**Passing rule:** A student passes if and only if every subject mark is at least 40. This is a synthetic data learning experiment, not software for official examination results. Subject names and count come from the training CSV header (all columns except `Result`).

## Setup
Run from this folder (tested with Python 3.12, pandas 2.2.3, scikit-learn 1.8.0 and matplotlib 3.10.8).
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
Small models are demonstration models, not validated production models. Direct examples are supplied in Python, subject names from the CSV header. For fully dynamic training use CSV.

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
Try 90,82,70; the small model incorrectly predicts Fail.

## Generate, evaluate, investigate and improve
The optional `omit-boundary` argument deliberately omits records with minimum exactly 40. Both resulting held-out test scores can be perfect even while the learnt model fails an exact-40 case.
```sh
python 08_generate_training.py multi_examples.csv training_data.csv omit-boundary
python 09_train_csv.py training_data.csv initial_model.pkl
python 05_predict_csv.py initial_model.pkl boundary_test.csv boundary_initial_results.csv
python 09_train_csv.py training_data.csv passing_model.pkl boundary_test.csv
python 05_predict_csv.py passing_model.pkl boundary_test.csv boundary_corrected_results.csv
python 04_predict_direct.py passing_model.pkl
python 05_predict_csv.py passing_model.pkl students.csv results.csv
```
The raw and enriched (Minimum only) models each scored 100% on 1,000 held-out rows of this intentionally incomplete dataset. The enriched model initially predicted both 39,75,80 and 40,75,80 as Fail; fitting supplementary labelled boundary cases corrected these. Those examples are no longer independent test cases after retraining. Use complete representative data for real learning.

## Add Hindi and History without changing the rule or generic programs
```sh
python 08_generate_training.py five_subjects.csv five_subject_training.csv
python 09_train_csv.py five_subject_training.csv five_subject_model.pkl
python 04_predict_direct.py five_subject_model.pkl
python 05_predict_csv.py five_subject_model.pkl five_subject_students.csv five_subject_results.csv
```
## Reordered input columns
```sh
python 05_predict_csv.py passing_model.pkl reordered_students.csv reordered_results.csv
```
The model selects its subjects by name in the stored order, regardless of input CSV column order.

CSV conventions: training columns contain integer marks 0–100, with exactly one `Result` column containing Pass/Fail. `Minimum` and `PredictedResult` are reserved. Prediction CSV can retain identifiers or other columns but must contain all trained subjects. Load only trusted, locally generated pickle files because Pickle can execute code. Saved models require compatible Python and library versions. No binary model is distributed; generate your own using the scripts.

For known deterministic passing rules, conventional software is the exact solution. Machine learning is an educational comparison here.

Learn With Champak — https://learnwithchampak.live/

## Configure maximum and passing marks separately for every subject
The initial 40/100 experiment remains available. For a school with different subject limits, edit `exam_policy.csv`:

```csv
Subject,MaxMarks,PassMarks
Maths,100,40
English,80,35
Science,50,20
Hindi,75,30
History,60,30
```

Passing requires all individual subject thresholds to be met. Out-of-range marks are invalid, not Fail. The exact conventional application reads the policy CSV; the training generator uses it for labelled examples. The classifier learns from actual marks and Result only (PassMarks are not model inputs). Prediction uses the model's saved maximum marks for validation. When changing the policy, regenerate labels and retrain and test before using the new model.

```sh
python 11_policy_rules.py exam_policy.csv
python 12_generate_policy_training.py exam_policy.csv policy_training.csv
python 13_train_policy_csv.py exam_policy.csv policy_training.csv policy_model.pkl
python 14_policy_direct_training.py exam_policy.csv policy_direct.pkl
python 04_predict_direct.py policy_model.pkl
python 04_predict_direct.py policy_direct.pkl
python 05_predict_csv.py policy_model.pkl policy_students.csv policy_results.csv
python 05_predict_csv.py policy_direct.pkl policy_students.csv policy_direct_results.csv
```

The CSV generator supports changing the subject names, count and each subject's maximum and passing marks without changing its source. Direct examples in script 14 are specific to the sample policy and must be adapted if its schema or labels change. The generic CSV trainer uses the policy for maximum validation, not for learning the pass/fail rule. In the example, 5,010 synthetic rows included 10 targeted boundary examples. The CSV-trained model scored 100% on 1,002 held-out rows, but that finite test does not prove universal correctness.
