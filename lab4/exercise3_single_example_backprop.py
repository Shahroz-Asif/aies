import numpy as np

np.random.seed(42)

def sigmoid(z):
    return 1 / (1 + np.exp(-np.clip(z, -500, 500)))

def sigmoid_derivative(a):
    return a * (1 - a)

def relu(z):
    return np.maximum(0, z)

def relu_derivative(a):
    return (a > 0).astype(float)

X_single = np.array([[1, 0]])
y_single = np.array([[1]])

input_size = 2
hidden_size = 3
output_size = 1
learning_rate = 1.0

W1 = np.random.randn(input_size, hidden_size) * 0.5
b1 = np.zeros((1, hidden_size))
W2 = np.random.randn(hidden_size, output_size) * 0.5
b2 = np.zeros((1, output_size))

print("Single Training Example: X =", X_single, ", y =", y_single)
print("\nInitial Weights:")
print(f"W1:\n{W1}")
print(f"W2:\n{W2}")

z1 = np.dot(X_single, W1) + b1
a1 = relu(z1)
z2 = np.dot(a1, W2) + b2
a2 = sigmoid(z2)

print(f"\nPrediction before update: {a2[0, 0]:.4f}")

m = 1
dz2 = (a2 - y_single) * sigmoid_derivative(a2) / m
dW2 = np.dot(a1.T, dz2)
db2 = np.sum(dz2, axis=0, keepdims=True)

da1 = np.dot(dz2, W2.T)
dz1 = da1 * relu_derivative(a1)
dW1 = np.dot(X_single.T, dz1)
db1 = np.sum(dz1, axis=0, keepdims=True)

W1 -= learning_rate * dW1
b1 -= learning_rate * db1
W2 -= learning_rate * dW2
b2 -= learning_rate * db2

z1 = np.dot(X_single, W1) + b1
a1 = relu(z1)
z2 = np.dot(a1, W2) + b2
a2 = sigmoid(z2)

print(f"Prediction after one update: {a2[0, 0]:.4f}")
print(f"\nUpdated W1:\n{W1}")
print(f"Updated W2:\n{W2}")
