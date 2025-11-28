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

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y = np.array([[0], [1], [1], [0]])

input_size = 2
hidden_size = 3
output_size = 1

W1 = np.random.randn(input_size, hidden_size) * 0.5
b1 = np.zeros((1, hidden_size))
W2 = np.random.randn(hidden_size, output_size) * 0.5
b2 = np.zeros((1, output_size))

z1 = np.dot(X, W1) + b1
a1 = relu(z1)
z2 = np.dot(a1, W2) + b2
a2 = sigmoid(z2)

print("Forward Pass:")
print(f"z1:\n{z1}")
print(f"\na1 (after ReLU):\n{a1}")
print(f"\nz2:\n{z2}")
print(f"\na2 (predictions):\n{a2}")

m = X.shape[0]
dz2 = (a2 - y) * sigmoid_derivative(a2) / m
dW2 = np.dot(a1.T, dz2)
db2 = np.sum(dz2, axis=0, keepdims=True)

da1 = np.dot(dz2, W2.T)
dz1 = da1 * relu_derivative(a1)
dW1 = np.dot(X.T, dz1)
db1 = np.sum(dz1, axis=0, keepdims=True)

print("\nBackward Pass Gradients:")
print(f"dW2:\n{dW2}")
print(f"\ndb2:\n{db2}")
print(f"\ndW1:\n{dW1}")
print(f"\ndb1:\n{db1}")
