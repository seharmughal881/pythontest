#PCA  principle component of analysis

# from sklearn.datasets import load_iris
# from sklearn.decomposition import PCA



# #dataset
# data=load_iris()

# X=data.data


# #PCA

# pca=PCA(n_components=3)
# x_pca=pca.fit_transform(X)
# print("original value",X.shape)
# print("After PCA",x_pca.shape)


#  #feature selection
# from sklearn.datasets import load_iris
# from sklearn.feature_selection import SelectKBest
# from sklearn.feature_selection import f_classif



# data=load_iris()

# x=data.data
# y=data.target

# skl= SelectKBest(score_func=f_classif, k=3)
# x_new=skl.fit_transform(x,y)


# print("original shape",x.shape)
# print("after feature selection",x_new.shape)


from sklearn.datasets import load_iris
from sklearn.model_selection import GridSearchCV
from sklearn.neighbors import KNeighborsClassifier

iris = load_iris()

X = iris.data
y = iris.target

params = {
    'n_neighbors':[1,3,5,7,9]
}

grid = GridSearchCV(
    KNeighborsClassifier(),
    params,
    cv=5
)

grid.fit(X,y)

print("Best K:", grid.best_params_)
print("Best Accuracy:", grid.best_score_)

