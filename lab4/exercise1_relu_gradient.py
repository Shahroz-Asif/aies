import numpy as np

np.random.seed(42)

def relu(z):
    return np.maximum(0, z)

def relu_derivative(z):
    return (z > 0).astype(float)

print("ReLU Gradient Derivation:")
print("ReLU(z) = max(0, z)")
print("Derivative: d/dz ReLU(z) = 1 if z > 0, else 0")

z_values = np.array([-2, -1, 0, 1, 2])
relu_output = relu(z_values)
gradient = relu_derivative(z_values)

print("\nz\t\tReLU(z)\t\tGradient")
for z, r, g in zip(z_values, relu_output, gradient):
    print(f"{z}\t\t{r}\t\t{g}")
