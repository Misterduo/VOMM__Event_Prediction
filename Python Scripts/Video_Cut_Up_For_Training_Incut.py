import cv2
import matplotlib.pyplot as plt
import numpy as np
import os
import csv
import tensorflow as tf
import time

IMG_SIZE = 130
# Step 1: Load the video
video_path = 'D:/Master Thesis Work&Code/Code_1.0/venv/videos/Train2.mp4'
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
# Time at which the frames are captured, start
print("Start cutting up the video into frames")
start_time = time.time()
frame_count = 0
folder_count = 1
images_in_current_folder = 0
os.makedirs(os.path.join(output_folder, f'folder_{folder_count}'), exist_ok=True)
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame_count += 1
    if frame_count % 10 == 0:  # Process every tenth frame
        # Crop the frame to the desired width
        new_frame_count = frame_count // 10
        folder_path = os.path.join(output_folder, f'folder_{folder_count}')
        frame_filename = os.path.join(folder_path, f'frame_{new_frame_count:04d}.jpg')
        cv2.imwrite(frame_filename, frame)
        images_in_current_folder += 1
        if images_in_current_folder == 100:
            # Create a new folder for the next 100 images
            folder_count += 1
            images_in_current_folder = 0
            os.makedirs(os.path.join(output_folder, f'folder_{folder_count}'), exist_ok=True)

print('All Frames Were Saved')
# Time at which the frames are captured, end, minutes and seconds, rounded to 2 decimals
end_time = time.time()
minutes = int((end_time - start_time) // 60)
seconds = (end_time - start_time) % 60
print("The video frame separation took", minutes, "minutes and", round(seconds, 2), "seconds")
#Count of frames divided by 10, because we are saving every tenth frame
print(f'Count of Frames: {frame_count // 10}')