import sys
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree
from common import load_model

data = load_model(sys.argv[1])
model = data["model"]
names = list(model.feature_names_in_)
plot_tree(model, feature_names=names, class_names=model.classes_, filled=True)
plt.tight_layout()
plt.show()
