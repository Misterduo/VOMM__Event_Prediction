import cv2
import matplotlib.pyplot as plt
import numpy as np
import os
import csv
import tensorflow as tf
import time



IMG_SIZE = 120
# Step 1: Load the video
video_path = 'D:/Master Thesis Work&Code/Code_1.0/venv/videos/Test_Run/Part_1.mp4'
cap = cv2.VideoCapture(video_path)
print('Video Loaded Successfully')

# Video height and width
height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
print(f'Height {height}, Width {width}')

# Create a folder to save frames
output_folder = 'frames'
os.makedirs(output_folder, exist_ok=True)
print('Folder Was Created')

# Step 2 and 3: Read every seventh frame and save it in the folder
#Time at which the frames are captured, start
print("Start cutting up the video into frames")
start_time = time.time()
frame_count = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame_count += 1
    if frame_count % 7 == 0:  # Process every seventh frame
        # Crop the frame to the desired width
        cropped_frame = frame[:, 435:845]  # Assuming 435 pixels from left and 845 pixels from the right
        new_frame_count = frame_count // 7
        frame_filename = os.path.join(output_folder, f'frame_{new_frame_count:04d}.jpg')
        cv2.imwrite(frame_filename, cropped_frame)
print('All Frames Were Saved')
#Time at which the frames are captured, end, minutes and seconds, rounded to 2 decimals
end_time = time.time()
print("The video frame separation took", round((end_time - start_time) // 60), "minutes and", round((end_time - start_time) % 60), "seconds")
print(f'Count of Frames: {frame_count}')

model = tf.keras.models.load_model("32x2-CNN_Anna.model")

# Function to predict categories for all images in the output folder and save predictions to a CSV
print("Start predicting the categories")
start_time = time.time()
def predict_and_save_to_csv(output_folder, model, CATEGORIES):
    predictions = []
    previous_category = None # To indicate, that the first frame is not assigned to any category yet

    for filename in os.listdir(output_folder):
        if filename.endswith(".jpg"):
            IMG_SIZE = 120
            filepath = os.path.join(output_folder, filename)
            img_array = cv2.imread(filepath, cv2.IMREAD_GRAYSCALE)
            img_array = cv2.resize(img_array, (IMG_SIZE, IMG_SIZE))
            img_array = img_array.reshape(-1, IMG_SIZE, IMG_SIZE, 1)
            prediction = model.predict([img_array])[0]

            if previous_category is None:
                # If previous_category is not assigned, choose the highest probability category
                predicted_category_index = prediction.argmax()
                predicted_category = CATEGORIES[predicted_category_index]
                previous_category = predicted_category
            else:
                # Filter predictions based on valid sequences
                valid_sequence = VALID_SEQUENCES.get(previous_category, [])
                valid_indices = [CATEGORIES.index(category) for category in valid_sequence]
                valid_prediction_indices = [i for i in range(len(prediction)) if i in valid_indices]

                if valid_prediction_indices:
                    # Get the index with the highest probability among valid predictions
                    predicted_category_index = max(valid_prediction_indices, key=lambda i: prediction[i])
                    predicted_category = CATEGORIES[predicted_category_index]
                else:
                    # If no valid predictions found, choose the highest probability overall
                    predicted_category_index = prediction.argmax()
                    predicted_category = CATEGORIES[predicted_category_index]

                # Update the previous category for the next iteration
                previous_category = predicted_category

            predictions.append(predicted_category)

    #Record how much time it took to predict the categories
    end_time = time.time()
    print("The prediction of categories took", round((end_time - start_time) // 60), "minutes and", round((end_time - start_time) % 60), "seconds")

    # Save predictions to a CSV file
    with open('predictions_new.csv', mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Frame Number", "Predicted Category"])
        for i, category in enumerate(predictions, start=1):
            writer.writerow([i, category])

# Call the function to predict and save to CSV
predict_and_save_to_csv(output_folder, model, CATEGORIES)

# #Delete all frames from the folder
# for filename in os.listdir(output_folder):
#     file_path = os.path.join(output_folder, filename)
#     try:
#         if os.path.isfile(file_path) or os.path.islink(file_path):
#             os.unlink(file_path)
#     except Exception as e:
#         print('Failed to delete %s. Reason: %s' % (file_path, e))
# print('All frames were deleted from the folder', output_folder)






