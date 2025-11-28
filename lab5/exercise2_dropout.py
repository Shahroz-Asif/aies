import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Flatten, Dropout
from tensorflow.keras.utils import to_categorical

tf.random.set_seed(42)

(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
x_train = x_train.astype('float32') / 255.0
x_test = x_test.astype('float32') / 255.0
y_train_cat = to_categorical(y_train, num_classes=10)
y_test_cat = to_categorical(y_test, num_classes=10)

print("Model WITHOUT Dropout:")
model1 = Sequential([
    Flatten(input_shape=(28, 28)),
    Dense(128, activation='relu'),
    Dense(64, activation='relu'),
    Dense(10, activation='softmax')
])
model1.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
history1 = model1.fit(x_train, y_train_cat, epochs=10, batch_size=32, 
                     validation_data=(x_test, y_test_cat), verbose=0)
test_acc1 = model1.evaluate(x_test, y_test_cat, verbose=0)[1]
print(f"Test Accuracy: {test_acc1:.4f}")

print("\nModel WITH Dropout:")
model2 = Sequential([
    Flatten(input_shape=(28, 28)),
    Dense(128, activation='relu'),
    Dropout(0.3),
    Dense(64, activation='relu'),
    Dropout(0.3),
    Dense(10, activation='softmax')
])
model2.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
history2 = model2.fit(x_train, y_train_cat, epochs=10, batch_size=32, 
                     validation_data=(x_test, y_test_cat), verbose=0)
test_acc2 = model2.evaluate(x_test, y_test_cat, verbose=0)[1]
print(f"Test Accuracy: {test_acc2:.4f}")

print(f"\nAccuracy Difference: {abs(test_acc2 - test_acc1):.4f}")
