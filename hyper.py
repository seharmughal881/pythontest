# from sklearn.datasets import load_iris
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.model_selection  import GridSearchCV

# iris=load_iris()

# x=iris.data
# y=iris.target



# params={
#     'n_estimators':[50,60,100,500,65],
#     'max_depth':[2,4,6,7]
# }


# grid=GridSearchCV(
#     RandomForestClassifier(),
#     params,
#     cv=5,
#     n_iter=5


# )
# grid.fit(x,y)

# print(grid.best_params_)
# print(grid.best_score_)




from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "Ali", "age": 20},
    {"id": 2, "name": "Sara", "age": 22}
]

@app.get("/")
def home():
    return {"message": "Welcome to Student API"}

@app.get("/students")
def get_students():
    return students

