import sys
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from common import prepare_features, save_model
from policy import read_policy, maximum_marks

policy = read_policy(sys.argv[1])
subjects = list(policy)
# Examples specifically for the sample exam_policy.csv, in CSV subject order.
X = pd.DataFrame([
    [40,35,20,30,30], [100,34,50,75,60], [90,50,19,40,50],
    [75,60,30,50,45], [100,80,50,75,60], [60,50,40,30,29],
    [39,80,50,75,60], [100,80,50,29,60],
    [100,80,20,75,60], [100,35,50,75,60]
], columns=subjects)
y = ["Pass","Fail","Fail","Pass","Pass","Fail","Fail","Fail","Pass","Pass"]
max_marks = maximum_marks(policy)
X = prepare_features(X, subjects, max_marks=max_marks)
model = DecisionTreeClassifier(random_state=42).fit(X, y)
save_model(sys.argv[2], model, subjects, max_marks=max_marks)
print("Direct demonstration model saved (not evaluated)")
