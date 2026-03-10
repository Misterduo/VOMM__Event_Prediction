import csv
import os
from pytube import Playlist
import time
import cv2
import matplotlib.pyplot as plt
import numpy as np
import os
import csv
import tensorflow as tf
import time
import shutil
from collections import defaultdict
#import tracemalloc

from .categories import CATEGORIES
from .event_index_mapping import event_index_mapping
from .valid_sequences import VALID_SEQUENCES

IMG_SIZE = 130
output_size = (410, 720)

# Text file containing playlist URLs
playlist_file_path = 'Youtube_Playlists.txt'

# CSV file path
csv_file_path = f'D:/Master Thesis Work&Code/Code_1.0/User_Event_Database.csv'

if not os.path.exists(csv_file_path):
    with open(csv_file_path, 'w', newline='') as csv_file:
        csv_writer = csv.writer(csv_file)
        # Write the header row
        csv_writer.writerow(['Identity', 'User', 'Log_Count', 'Log_Date', 'Play_Duration', 'Predicted_Events'])

# Read playlist URLs from the text file
with open(playlist_file_path, 'r') as playlist_file:
    playlist_urls = [line.strip() for line in playlist_file if line.strip()]

# Iterate through each playlist URL in the file
for playlist_url in playlist_urls:
    # Create a Playlist object
    playlist = Playlist(playlist_url)
    playlist_length = playlist.length  # Get the total number of videos in the playlist

    # Extract channel (owner) name from the playlist URL
    owner = playlist.owner.strip()

    # Create a unique folder for each playlist based on the channel (owner) name
    video_path = f'D:\\Master Thesis Work&Code\\Code_1.0\\venv\\videos\\Playlist\\{owner}'

    if not os.path.exists(video_path):
        os.makedirs(video_path)

    # Start Timer
    total_start_time = time.time()

    # Create a variable to store the total video length
    total_video_length = 0

    #tracemalloc.start()

    # Start enumeration from video 1
    videos_list = list(playlist.videos)
    start_video_index = 110

    # Iterate through the videos in the playlist, download each one, and get title and upload date
    for index, video in enumerate(videos_list[start_video_index - 1:], start=start_video_index):

        # Choose the stream with the desired resolution and file format (e.g., 720p MP4)
        stream = video.streams.filter(res="720p", file_extension="mp4").first()

        # Download the video to the specific directory
        video_title = video.title.replace('/', '').replace('|', '').replace(':', '').replace('%', '').replace('?', '').replace('@', '').replace('\\', '').replace('/', '').replace(':', '').replace('*', '').replace('"', '').replace("'", '').replace('<', '').replace('>', '').replace('~', '').replace('`', '').replace('#', '').replace('^', '').replace('=', '').replace('{', '').replace('}', '').replace(';', '').replace(',', '').replace('$', '').replace('.', '')
        upload_date = video.publish_date
        playing_length = video.length

        # Add the video length to the total
        total_video_length += playing_length

        stream.download(output_path=video_path)

        downloaded_video_path = os.path.join(video_path, f'{video_title}.mp4')

        # Define the new name for the video
        new_video_name = f"{owner} Video {index}"

        # Rename the downloaded video
        new_video_path = os.path.join(video_path, f'{new_video_name}.mp4')
        if os.path.exists(new_video_path):
            # If the file already exists, add a timestamp to make it unique
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            new_video_path = os.path.join(video_path, f'{new_video_name}_{timestamp}.mp4')

        os.rename(downloaded_video_path, new_video_path)

        # Step 1: Load the video
        video_cut = f'D:\\Master Thesis Work&Code\\Code_1.0\\venv\\videos\\Playlist\\{owner}\\{new_video_name}.mp4'
        cap = cv2.VideoCapture(video_cut)

        # Video height and width
        height = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
        width = cap.get(cv2.CAP_PROP_FRAME_WIDTH)

        # Create a folder to save frames
        output_folder = 'frames'
        os.makedirs(output_folder, exist_ok=True)

        # Step 2 and 3: Read every seventh frame and save it in the folder
        # Time at which the frames are captured, start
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
                cropped_frame = frame[:, 435:845]  # Assuming 435 pixels from left and 845 pixels from the right (We also can do 480:1030) / frame[35:-40, 455:-455] / frame[:, 435:845]
                resized_frame = cv2.resize(cropped_frame, output_size)
                new_frame_count = frame_count // 10
                folder_path = os.path.join(output_folder, f'folder_{folder_count}')
                frame_filename = os.path.join(folder_path, f'frame_{new_frame_count:04d}.jpg')
                cv2.imwrite(frame_filename, resized_frame)
                images_in_current_folder += 1
                if images_in_current_folder == 100:
                    # Create a new folder for the next 100 images
                    folder_count += 1
                    images_in_current_folder = 0
                    os.makedirs(os.path.join(output_folder, f'folder_{folder_count}'), exist_ok=True)

        # Time at which the frames are captured, end, minutes and seconds, rounded to 2 decimals
        end_time = time.time()
        minutes = int((end_time - start_time) // 60)
        seconds = (end_time - start_time) % 60

        model = tf.keras.models.load_model("New-CNN_TrTeVa-234-2024")

        # Function to predict categories for all images in the output folder and save predictions to a CSV
        start_time = time.time()


        def predict_and_save_to_csv(output_folder, model, CATEGORIES):
            predictions = []
            previous_category = None  # To indicate that the first frame is not assigned to any category yet

            # Iterate through each folder in the 'output_folder'
            folder_count = 1
            while True:
                folder_path = os.path.join(output_folder, f'folder_{folder_count}')
                if not os.path.exists(folder_path):
                    break  # No more folders, exit the loop

                for filename in os.listdir(folder_path):
                    if filename.endswith(".jpg"):
                        IMG_SIZE = 130
                        filepath = os.path.join(folder_path, filename)
                        img_array = cv2.imread(filepath, cv2.IMREAD_GRAYSCALE)
                        img_array = cv2.resize(img_array, (IMG_SIZE, IMG_SIZE))
                        img_array = img_array.reshape(-1, IMG_SIZE, IMG_SIZE, 1)

                        # Normalize the image data
                        img_array = np.array(img_array)
                        img_array = img_array / 255.0

                        if previous_category is None:
                            # If previous_category is not assigned, choose the highest probability category
                            predicted_category_index = model.predict([img_array], verbose=0)[0].argmax()
                            predicted_category = CATEGORIES[predicted_category_index]
                            previous_category = predicted_category
                        else:
                            prediction = model.predict([img_array], verbose=0)[0]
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

                        predicted_event_index = event_index_mapping[predicted_category]
                        predictions.append(predicted_event_index)

                # Reset the previous_category for the next folder
                previous_category = None

                # Move to the next folder
                folder_count += 1

            # Record how much time it took to predict the categories
            end_time = time.time()
            print("The prediction of categories took", round((end_time - start_time) // 60), "minutes and",
                  round((end_time - start_time) % 60), "seconds")

                # Write the video information to a CSV file
            with open(csv_file_path, 'a', newline='') as csv_file:
                csv_writer = csv.writer(csv_file)
                csv_writer.writerow([new_video_name, owner, index, upload_date, playing_length, predictions])

        # Call the function to predict and save to CSV
        predict_and_save_to_csv(output_folder, model, CATEGORIES)
        # Delete all frames from the folder
        for foldername in os.listdir(output_folder):
            folder_path = os.path.join(output_folder, foldername)
            try:
                if os.path.isdir(folder_path):
                    shutil.rmtree(folder_path)
            except Exception as e:
                print('Failed to delete %s. Reason: %s' % (folder_path, e))

        print('All folders were deleted from the folder', output_folder)

        # Release the video capture object
        cap.release()

        #Release TensorFlow objects
        tf.keras.backend.clear_session()

        # Delete the video file specified by video_cut
        if os.path.exists(video_cut):
            os.remove(video_cut)
            print(f"Deleted file: {new_video_name}")
        else:
            print(f"File {new_video_name} does not exist.")
        print('-' * 30)  # Prints 30 dashes

        # Could be used to track the memory leaking
        #snapshot1 = tracemalloc.take_snapshot()
        #if 'snapshot2' in locals():
        #    top_stats = snapshot1.compare_to(snapshot2, 'lineno')
        #    print("[ Top 10 differences ]")
        #    for stat in top_stats[:10]:
        #        print(stat)
        #snapshot2 = snapshot1

    # End Timer
    total_end_time = time.time()

    # Calculate the total combined video length in minutes and seconds
    total_minutes = total_video_length // 60
    total_seconds = total_video_length % 60

    print(f"All videos in the playlist '{playlist_url}' have been downloaded!")
    # Download took how much minutes and seconds
    print("The video download took", round((total_end_time - total_start_time) // 60), "minutes and", round((total_end_time - total_start_time) % 60), "seconds")
    print("The total playlist amounts to", round(total_minutes), "minutes and", round(total_seconds), "seconds")
    print("\n" + "="*50 + "\n")  # Separate output for each playlist

