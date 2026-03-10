import cv2
import matplotlib.pyplot as plt
import numpy as np
import os
import csv
import pickle
import random
import time

import matplotlib
matplotlib.use('TkAgg')  # Use the TkAgg backend (you can also try 'Qt5Agg')

# Step 4: Grayscale the images and save them as a CSV file

from .categories import CATEGORIES

clean = "D:/Master Thesis Work&Code/Code_1.0/venv/labelled/Validation_New"

IMG_SIZE = 130

validation_data = []

print("Start creating validation data")

#Save time at which the validation data creation started
start_time = time.time()

def create_validation_data():
    for category in CATEGORIES:
        path = os.path.join(clean, category)
        class_num = CATEGORIES.index(category)
        for img in os.listdir(path):
            try:
                img_array = cv2.imread(os.path.join(path, img), cv2.IMREAD_GRAYSCALE)
                new_array = cv2.resize(img_array, (IMG_SIZE, IMG_SIZE))
                validation_data.append([new_array, class_num])
            except Exception as e:
                pass

create_validation_data()

#State the number of images in the validation dataset
print('The number of images in the validation dataset is', len(validation_data))


print("Start shuffling validation data")

random.shuffle(validation_data)

for sample in validation_data[:10]:
    print(sample[1])

X = []
y = []

#Divide the validation data into features and labels

for features, label in validation_data:
    X.append(features)
    y.append(label)

X = np.array(X).reshape(-1, IMG_SIZE, IMG_SIZE, 1)

#Save the time at which the training data creation ended
end_time = time.time()

#Show the time it took to create the validation data in minutes and seconds, and round the minutes and seconds to the nearest integer
print("The validation data creation took", round((end_time - start_time) // 60), "minutes and", round((end_time - start_time) % 60), "seconds")

#Save the validation data as a pickle file
pickle_out = open("X_validation.pickle", "wb")
pickle.dump(X, pickle_out)
pickle_out.close()

pickle_out = open("y_validation.pickle", "wb")
pickle.dump(y, pickle_out)
pickle_out.close()

#The end of the validation data creation
print("The validation data creation is finished")