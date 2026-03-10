import tensorflow as tf
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, Activation, Flatten, Conv2D, MaxPooling2D, BatchNormalization

from tensorflow.keras.callbacks import TensorBoard
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import LearningRateScheduler
import pickle
import time
import matplotlib
matplotlib.use('TkAgg')  # Set the Matplotlib backend to TkAgg

import matplotlib.pyplot as plt
from tensorflow.compat.v1 import ConfigProto
from tensorflow.compat.v1 import InteractiveSession
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping

#Limit GPU memory usage to 35%
config = ConfigProto()
config.gpu_options.per_process_gpu_memory_fraction = 0.40
session = InteractiveSession(config=config)

from .categories import CATEGORIES

# Load training and validation datasets
X_train = pickle.load(open("X_training.pickle", "rb"))
y_train = pickle.load(open("y_training.pickle", "rb"))
X_val = pickle.load(open("X_validation.pickle", "rb"))
y_val = pickle.load(open("y_validation.pickle", "rb"))

X_train = np.array(X_train)  # Convert X_train to a NumPy array
y_train = np.array(y_train)  # Convert y_train to a NumPy array
X_val = np.array(X_val)      # Convert X_val to a NumPy array
y_val = np.array(y_val)      # Convert y_val to a NumPy array

# Normalize pixel values to be between 0 and 1
X_train = X_train / 225.0
X_val = X_val / 225.0

#Visualize a subset of images from the training dataset
plt.figure(figsize=(10, 10))
for i in range(25):  # Change 25 to the number of images you want to visualize
    plt.subplot(5, 5, i + 1)
    plt.xticks([])
    plt.yticks([])
    plt.grid(False)
    plt.imshow(X_train[i], cmap=plt.cm.binary)  # Assuming X_train contains your training images
    label = y_train[i]  # Assuming y_train contains your training labels
    if CATEGORIES:
        plt.xlabel(CATEGORIES[label])
    else:
        plt.xlabel(str(label))
plt.show()

#Visualize a subset of images from the validation dataset
plt.figure(figsize=(10, 10))
for i in range(25):  # Change 25 to the number of images you want to visualize
    plt.subplot(5, 5, i + 1)
    plt.xticks([])
    plt.yticks([])
    plt.grid(False)
    plt.imshow(X_val[i], cmap=plt.cm.binary)  # Assuming X_val contains your validation images
    label = y_val[i]  # Assuming y_val contains your validation labels
    if CATEGORIES:
        plt.xlabel(CATEGORIES[label])
    else:
        plt.xlabel(str(label))
plt.show()

#Define your model parametors here
dense_layers = [0]
layer_sizes = [32]
conv_layers = [2]

#Model Structure
for dense_layer in dense_layers:
    for layer_size in layer_sizes:
        for conv_layer in conv_layers:
            NAME = "{}-conv-{}-nodes-{}-dense-{}".format(conv_layer, layer_size, dense_layer, int(time.time()))
            tensorboard = TensorBoard(log_dir='logs/{}'.format(NAME))
            print(NAME)
            model = Sequential()
            model.add(Conv2D(layer_size, (3, 3), input_shape=X_train.shape[1:]))
            model.add(BatchNormalization())
            model.add(Activation("relu"))
            model.add(MaxPooling2D(pool_size=(2, 2)))

            for l in range(conv_layer - 1):
                model.add(Conv2D(layer_size, (3, 3), input_shape=X_train.shape[1:]))
                model.add(BatchNormalization())
                model.add(Activation("relu"))
                model.add(MaxPooling2D(pool_size=(2, 2)))

            model.add(Flatten())
            for l in range(dense_layer):
                model.add(Dense(layer_size, activation="relu"))
                model.add(Activation("relu"))
                model.add(Dropout(0.5))
            #Changed the output layer for multi-class classification
            model.add(Dense(234, activation='softmax'))  # 234 units for 234 unique labels


            def lr_schedule(epoch):
                if epoch < 30:
                    return 0.001
                elif epoch < 35:
                    return 0.0001
                else:
                    return 0.00001


            lr_scheduler = LearningRateScheduler(lr_schedule)

            # Update model.compile to use the Adam optimizer
            model.compile(loss="sparse_categorical_crossentropy",
                          optimizer=Adam(learning_rate=0.001),
                          metrics=['accuracy'])

            #Train the model
            #Time it takes to train the model
            print("Start training the model")
            start_time = time.time()
            # Define the ModelCheckpoint callback to save the best model
            model_checkpoint = ModelCheckpoint('New-CNN_TrTeVa-234-2024', save_best_only=True, monitor='val_accuracy', mode='max',
                                               verbose=1)

            # Define the EarlyStopping callback to stop training if validation accuracy doesn't improve for 5 epochs
            early_stopping = EarlyStopping(monitor='val_accuracy', patience=10, verbose=1)

            # Train the model with both callbacks
            history = model.fit(X_train, y_train, batch_size=20, epochs=40, validation_data=(X_val, y_val),
                                callbacks=[model_checkpoint, early_stopping, tensorboard])
            end_time = time.time()
            # Time it takes to train the model, in minutes and seconds rounded to the nearest integer
            print("The model took", round((end_time - start_time) // 60), "minutes and", round((end_time - start_time) % 60), "seconds to train")
            # Best model results, print the latest epoch results
            print("The best model results are:")
            for epoch, val_acc, val_loss in zip(range(1, len(history.history['val_accuracy']) + 1),
                                                history.history['val_accuracy'],
                                                history.history['val_loss']):
                print(f"Epoch {epoch}/{len(history.history['val_accuracy'])}:")
                print(f"Validation Loss: {val_loss:.4f}")
                print(f"Validation Accuracy: {val_acc:.4f}")

# # Make predictions on the validation dataset (X_val and y_val)
# #Validation predictions
# val_predictions = model.predict(X_val)
# print("Validation prediction completed")
#
# # Plot a few validation images along with their predicted values
# # Define a function to plot the predicted value array
# def plot_image(i, predictions_array, true_label, img):
#     true_label, img = true_label[i], img[i]
#     plt.grid(False)
#     plt.xticks([])
#     plt.yticks([])
#     plt.imshow(img, cmap=plt.cm.binary)  # Plot the image
#     predicted_label = np.argmax(predictions_array[i])  # Get the predicted label for this image
#     if predicted_label == true_label:
#         color = 'blue'  # Label the image as correct if the predicted label matches the true label
#     else:
#         color = 'red'  # Label the image as incorrect if the predicted label doesn't match the true label
#     plt.xlabel("{} {:2.0f}% ({})".format(class_names[predicted_label],
#                                          100 * np.max(predictions_array[i]),
#                                          class_names[true_label]),
#                color=color)
#
# # Define a function to plot the predicted value array
# def plot_value_array(i, predictions_array, true_label):
#     true_label = true_label[i]
#     plt.grid(False)
#     plt.xticks([])
#     plt.yticks([])
#     thisplot = plt.bar(range(84), predictions_array[i], color="#777777")
#     plt.ylim([0, 1])
#     predicted_label = np.argmax(predictions_array[i])
#
#     thisplot[predicted_label].set_color('red')
#     thisplot[true_label].set_color('blue')
#
# print("Start plotting images")
# #Time it takes to plot the images
# start_time = time.time()
# num_rows = 5
# num_cols = 5
# num_images = num_rows * num_cols
# plt.figure(figsize=(2 * 2 * num_cols, 2 * num_rows))
# for i in range(num_images):
#     plt.subplot(num_rows, 2 * num_cols, 2 * i + 1)
#     plot_image(i, val_predictions, y_val, X_val)
#     plt.subplot(num_rows, 2 * num_cols, 2 * i + 2)
#     plot_value_array(i, val_predictions, y_val)
# plt.show()
# print("Image plotting completed")
#
# #Time it takes to plot the images, in minutes and seconds rounded to the nearest integer
# end_time = time.time()
# print("The image plotting took", round((end_time - start_time) // 60), "minutes and", round((end_time - start_time) % 60), "seconds")
#
# #Evaluate the model on the validation dataset
# val_loss, val_acc = model.evaluate(X_val, y_val)
#
# #Print the validation accuracy, rounded to 2 decimal places
# print("The validation accuracy is", round(val_acc, 2))

#Save the model
model.save('New-CNN_TrTeVa_234-2024.model')
print("Last Model saved")

