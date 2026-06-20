# from fastapi import FastAPI

# app=FastAPI()

# # @app.get("/")
# # def student():
# #     return {"this is our first fastapi lecture"}

# students=[
#     {"id":1 , "name" : "maria" , "age" : "20"},
#     {"id":2 , "name" : "sajid" , "age" : "21"},
# ]


# @app.get("/students")
# def get_students():
#     return students

# @app.post("/students")
# def add_student(student: dict):
#     students.append(student)
#     return("student added successfully",student)


# @app.delete("/students/{student_id}")
# def delete_student(student_id:int):
#     for student in students:
#         if student["id"] == student_id:
#             students.remove(student)
#             return{"student deleted successfully"}
#     return{"student not found"}    






import tensorflow as tf

x = tf.constant([[1,2],
                 [3,4]])

print(x)


import tensorflow as tf
from tensorflow import keras
import numpy as np

# Training Data
hours = np.array([1,2,3,4,5,6,7], dtype=float)

result = np.array([0,0,0,1,1,1,1], dtype=float)

# Neural Network Model
model = keras.Sequential([
    
    # Hidden Layer
    keras.layers.Dense(5, activation='relu', input_shape=[1]),

    # Output Layer
    keras.layers.Dense(1, activation='sigmoid')
])

# Compile Model
model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# Train Model
model.fit(hours, result, epochs=100)

# Prediction
prediction = model.predict(np.array([8]))

print(prediction)