import tensorflow as tf
from tensorflow import keras
import numpy as np

hour = np.array([2,3,4,5,6,7,8], dtype=float)
result = np.array([0,0,0,0,1,1,1], dtype=float)

model = keras.Sequential([
    keras.Input(shape=(1,)),
    keras.layers.Dense(5, activation='relu'),
    keras.layers.Dense(1, activation='sigmoid')
])

model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

model.fit(hour, result, epochs=10)

prediction = model.predict(np.array([9]))

print(prediction)

