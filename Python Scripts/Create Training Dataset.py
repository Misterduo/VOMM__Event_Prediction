import cv2
import matplotlib.pyplot as plt
import numpy as np
import os
import csv
import time
import pickle

import matplotlib
matplotlib.use('TkAgg')  # Use the TkAgg backend (you can also try 'Qt5Agg')

# Step 4: Grayscale the images and save them as a CSV file

from .categories import CATEGORIES

clean = "D:/Master Thesis Work&Code/Code_1.0/venv/labelled/Train"

IMG_SIZE = 130

training_data = []

print("Start creating training data")

#Save time at which the training data creation started
start_time = time.time()

def create_training_data():
    for category in CATEGORIES:
        path = os.path.join(clean, category)
        class_num = CATEGORIES.index(category)
        for img in os.listdir(path):
            try:
                img_array = cv2.imread(os.path.join(path, img), cv2.IMREAD_GRAYSCALE)
                new_array = cv2.resize(img_array, (IMG_SIZE, IMG_SIZE))
                training_data.append([new_array, class_num])
            except Exception as e:
                pass


create_training_data()

#State the number of images in the training dataset
print('The number of images in the training dataset is', len(training_data))

import random

print("Start shuffling training data")

random.shuffle(training_data)

for sample in training_data[:10]:
    print(sample[1])

X = []
y = []

#Divide the training data into features and labels

for features, label in training_data:
    X.append(features)
    y.append(label)

X = np.array(X).reshape(-1, IMG_SIZE, IMG_SIZE, 1)

#Save the time at which the training data creation ended
end_time = time.time()

#Show the time it took to create the training data in minutes and seconds, and round the minutes and seconds to the nearest integer
print("The training data creation took", round((end_time - start_time) / 60), "minutes and", round((end_time - start_time) % 60), "seconds")

#Save the training data as a pickle file

pickle_out = open("X_training.pickle", "wb")
pickle.dump(X, pickle_out)
pickle_out.close()

pickle_out = open("y_training.pickle", "wb")
pickle.dump(y, pickle_out)
pickle_out.close()

#The end of the training data creation
print("The training data creation is finished")

