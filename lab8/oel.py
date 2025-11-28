from tensorflow import keras
import numpy as np

# Synthetic Data
# Features: Queue waiting time, service time, customer mood, customer satisfaction
# Customer Mood: 0-1 Good to Bad
# Customer Satisfaction: 0=Low, 1=Medium, 2=High
batch_size = 32
n_samples = batch_size * 64

queue_time = np.random.rand(n_samples, 1)
service_time = np.random.rand(n_samples, 1)
customer_mood = np.random.rand(n_samples, 1)

# Exponential distribution of satisfaction based on queue time, service time, and mood
satisfaction_score = 1 / (1 + (queue_time + service_time) * (0.5 + customer_mood))

y = (satisfaction_score.flatten() * 3).astype(int)
y = np.clip(y, 0, 2)
X = np.hstack([queue_time, service_time, customer_mood, satisfaction_score])

# TensorFlow Model
model = keras.Sequential([
    keras.layers.Dense(64, activation='relu', input_shape=(4,)),
    keras.layers.Dense(32, activation='relu'),
    keras.layers.Dense(3, activation='softmax')
])
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
model.fit(X, y, epochs=100, batch_size=batch_size, validation_split=0.2)


# Predictions
prediction_dataset = X[:50]
predictions = model.predict(prediction_dataset)
predicted_classes = np.argmax(predictions, axis=1)

wait_time_scale = 15
service_time_scale = 5

for dataset, prediction in zip(prediction_dataset, predicted_classes):
    print(f"Queue Waiting Time: {(dataset[0] * wait_time_scale)}, Service Time: {dataset[1] * service_time_scale}, Customer Mood: {dataset[2]}, Predicted Satisfaction: {prediction}")