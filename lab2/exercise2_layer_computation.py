import numpy as np

np.random.seed(42)

def relu(z):
    return np.maximum(0, z)

input_size = 2
layer1_size = 3
layer2_size = 3
output_size = 1

W1 = np.random.randn(input_size, layer1_size) * 0.5
b1 = np.zeros((1, layer1_size))
W2 = np.random.randn(layer1_size, layer2_size) * 0.5
b2 = np.zeros((1, layer2_size))
W3 = np.random.randn(layer2_size, output_size) * 0.5
b3 = np.zeros((1, output_size))

X = np.array([[1.0, 0.5]])

print("Input:")
print(X)
print("\nLayer 1:")
z1 = np.dot(X, W1) + b1
a1 = relu(z1)
print(f"z1 = {z1}")
print(f"a1 (after ReLU) = {a1}")

print("\nLayer 2:")
z2 = np.dot(a1, W2) + b2
a2 = relu(z2)
print(f"z2 = {z2}")
print(f"a2 (after ReLU) = {a2}")

print("\nOutput Layer:")
z3 = np.dot(a2, W3) + b3
output = relu(z3)
print(f"z3 = {z3}")
print(f"Final output (after ReLU) = {output}")
