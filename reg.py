# from sklearn.linear_model import LinearRegression
# import numpy as np
# #study hour input
# x=np.array([[1],[3],[5],[7]])

# #marks output
# y=np.array([400000,2000000,9000000,10000000])

# model=LinearRegression()
# model.fit(x,y)
# prediction=model.predict([[2]])
# print(prediction)


# from sklearn.linear_model import LogisticRegression
# import numpy as np
# #student marks
# x=np.array([[10],[9],[5],[7]])
# y=np.array([0,0,1,1])

# model=LogisticRegression()
# model.fit(x,y)
# logistic=model.predict([[2]])
# print(logistic)


# from sklearn.tree import DecisionTreeClassifier
# import numpy as np
# #loan approval
# x=np.array([[100000],[200000],[2000000],[4000000]])
# y=np.array([0,0,1,1])
# model=DecisionTreeClassifier()
# model.fit(x,y)
# decision=model.predict([[5000000]])
# print(decision)

# from sklearn.ensemble import RandomForestClassifier
# import numpy as np
#  #input
# x=np.array([[1],[2],[3],[4],[5],[6]])
# # output
# y=np.array([1,0,1,0,1,0])
# model= RandomForestClassifier(n_estimators=6)
# model.fit(x,y)
# predict=model.predict([[3]])
# print(predict)

from transformers import pipeline

model = pipeline("sentiment-analysis")

result = model("I hate Artificial Intelligence")
print(result)



