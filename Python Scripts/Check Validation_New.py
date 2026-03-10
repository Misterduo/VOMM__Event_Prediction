import pickle
import matplotlib.pyplot as plt
import numpy as np
import time
from tensorflow.keras.models import load_model
from tensorflow.keras.utils import to_categorical
import matplotlib
matplotlib.use('TkAgg')  # Set the Matplotlib backend to TkAgg

from .categories import CATEGORIES

# Load the first model
model = load_model('New-CNN_TrTeVa-234-2024')

# Load the second model
model2 = load_model('New-CNN_TPIV-234-2024')

# Load validation data
X_val = pickle.load(open("X_testing.pickle", "rb"))
y_val = pickle.load(open("y_testing.pickle", "rb"))

#CHECK
X_val = np.array(X_val)  # Convert X_val to a NumPy array
y_val = np.array(y_val)  # Convert y_val to a NumPy array

# Normalization of Pixels
X_val = X_val / 225.0

# Make predictions on the validation dataset for both models
val_predictions = model.predict(X_val)
val_predictions2 = model2.predict(X_val)

# Define the same plotting functions for both models
def plot_image(i, predictions_array, true_label, img):
    true_label, img = true_label[i], img[i]
    plt.grid(False)
    plt.xticks([])
    plt.yticks([])
    plt.imshow(img, cmap=plt.cm.binary)  # Plot the image
    predicted_label = np.argmax(predictions_array[i])  # Get the predicted label for this image
    if predicted_label == true_label:
        color = 'blue'  # Label the image as correct if the predicted label matches the true label
    else:
        color = 'red'  # Label the image as incorrect if the predicted label doesn't match the true label
    plt.xlabel("{} {:2.0f}% ({})".format(CATEGORIES[predicted_label],
                                         100 * np.max(predictions_array[i]),
                                         CATEGORIES[true_label]),
               color=color)

def plot_value_array(i, predictions_array, true_label):
    true_label = true_label[i]
    plt.grid(False)
    plt.xticks([])
    plt.yticks([])
    thisplot = plt.bar(range(234), predictions_array[i], color="#777777")
    plt.ylim([0, 1])
    predicted_label = np.argmax(predictions_array[i])

    thisplot[predicted_label].set_color('red')
    thisplot[true_label].set_color('blue')

# Start plotting images for the first model
start_time = time.time()
num_rows = 1
num_cols = 1
num_images = num_rows * num_cols
plt.figure(figsize=(2 * 2 * num_cols, 2 * num_rows))
for i in range(num_images):
    plt.subplot(num_rows, 2 * num_cols, 2 * i + 1)
    plot_image(i, val_predictions, y_val, X_val)
    plt.subplot(num_rows, 2 * num_cols, 2 * i + 2)
    plot_value_array(i, val_predictions, y_val)
plt.show()
end_time = time.time()
print("Image plotting for the first model took", round((end_time - start_time) // 60), "minutes and", round((end_time - start_time) % 60), "seconds")

# Start plotting images for the second model
start_time2 = time.time()
plt.figure(figsize=(2 * 2 * num_cols, 2 * num_rows))
for i in range(num_images):
    plt.subplot(num_rows, 2 * num_cols, 2 * i + 1)
    plot_image(i, val_predictions2, y_val, X_val)
    plt.subplot(num_rows, 2 * num_cols, 2 * i + 2)
    plot_value_array(i, val_predictions2, y_val)
plt.show()
end_time2 = time.time()
print("Image plotting for the second model took", round((end_time2 - start_time2) // 60), "minutes and", round((end_time2 - start_time2) % 60), "seconds")