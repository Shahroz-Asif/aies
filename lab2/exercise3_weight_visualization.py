import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

def sigmoid(z):
    return 1 / (1 + np.exp(-np.clip(z, -500, 500)))

W1 = np.array([[0.5, -0.3], [0.7, 0.4]])
b1 = np.array([[0.1, -0.2]])

X_fixed = np.array([[1.0, 1.0]])

weight_range = np.linspace(-2, 2, 20)
outputs = []

for w in weight_range:
    W1_modified = W1.copy()
    W1_modified[0, 0] = w
    z1 = np.dot(X_fixed, W1_modified) + b1
    a1 = sigmoid(z1)
    outputs.append(a1[0])

outputs = np.array(outputs)

plt.figure(figsize=(10, 6))
plt.plot(weight_range, outputs[:, 0], label='Neuron 1 output', marker='o')
plt.plot(weight_range, outputs[:, 1], label='Neuron 2 output', marker='s')
plt.xlabel('Weight W1[0,0] value')
plt.ylabel('Neuron output')
plt.title('Effect of Weight Change on Network Output')
plt.legend()
plt.grid(True)
plt.savefig('lab2/weight_visualization.png')
print("Visualization saved to weight_visualization.png")
plt.show()
