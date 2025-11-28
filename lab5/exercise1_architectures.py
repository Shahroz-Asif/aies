import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Flatten
from tensorflow.keras.utils import to_categorical

tf.random.set_seed(42)

(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
x_train = x_train.astype('float32') / 255.0
x_test = x_test.astype('float32') / 255.0
y_train_cat = to_categorical(y_train, num_classes=10)
y_test_cat = to_categorical(y_test, num_classes=10)

architectures = [
    [64, 32],
    [256, 128, 64],
    [512, 256]
]

for i, layers in enumerate(architectures):
    print(f"\n=== Architecture {i+1}: {layers} ===")
    model = Sequential([Flatten(input_shape=(28, 28))])
    for units in layers:
        model.add(Dense(units, activation='relu'))
    model.add(Dense(10, activation='softmax'))
    
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    history = model.fit(x_train, y_train_cat, epochs=5, batch_size=32, 
                       validation_data=(x_test, y_test_cat), verbose=0)
    
    test_loss, test_accuracy = model.evaluate(x_test, y_test_cat, verbose=0)
    print(f"Test Accuracy: {test_accuracy:.4f}")
