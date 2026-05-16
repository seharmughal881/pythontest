# import pandas as pd
# from sklearn.preprocessing import StandardScaler
# from sklearn.preprocessing import LabelEncoder 


# data={
#     "age":[21,22,None,45],
#     "gender":["male","female","female","male"],
#     "marks":[34,None,56,59]
# }
# df=pd.DataFrame(data)

# df["age"].fillna(df["age"].mean(), inplace=True)
# df["marks"].fillna(df["marks"].mean(), inplace=True)

# #encoding
# le= LabelEncoder()
# df["gender"]=le.fit_transform(df["gender"])


# #scaler
# scaler=StandardScaler()
# df[["age","marks"]]=scaler.fit_transform(df[["age","marks"]])

# print(df)




# from sklearn.linear_model import LinearRegression
# import numpy as np

# # Input data (study hours)
# X = np.array([[1], [2], [3], [4]])

# # Output data (marks)
# y = np.array([40, 50, 60, 70])

# # Create model
# model = LinearRegression()

# # Train model
# model.fit(X, y)

# # Predict
# prediction = model.predict([[9]])

# print(prediction)


from sklearn.linear_model  import LinearRegression
import numpy as np


x=np.array([[1],[2],[3],[4]])
y=np.array([40,60,50,70])

# create LinearRegression
model=LinearRegression()
model.fit(x,y)

prediction=model.predict([[5]])

print(prediction)