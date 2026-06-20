# from sklearn.datasets import make_circles
# import matplotlib.pyplot as plt 
# import numpy as np
# from sklearn.cluster import DBSCAN


# X,_=make_circles(n_samples=300 , noise=0.05)

# dbsca=DBSCAN(eps=0.27, min_samples=20)
# label=dbsca.fit_predict(X)
# plt.scatter(X[:,1],X[:,0] , c=label, cmap='plasma',s=10)
# plt.show()
# from sklearn.model_selection import RandomizedSearchCV
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.datasets import load_iris

# # Load dataset
# data = load_iris()

# X = data.data      # Features
# y = data.target    # Target

# # Model
# model = RandomForestClassifier()

# # Parameters
# params = {
#     'n_estimators': [10, 50, 100],
#     'max_depth': [2, 4, 6, 8]
# }

# # Random Search
# random_search = RandomizedSearchCV(
#     model,
#     params,
#     n_iter=4,
#     random_state=42
# )

# # Train
# random_search.fit(X, y)

# print(random_search.best_params_)



from sklearn.datasets import load_iris
from sklearn.feature_selection import SelectKBest
from sklearn.feature_selection import f_classif

# Dataset
data = load_iris()

X = data.data
y = data.target

# Select best 2 features
selector = SelectKBest(score_func=f_classif, k=5)

X_new = selector.fit_transform(X, y)

print("Original Shape:", X.shape)
print("New Shape:", X_new.shape)