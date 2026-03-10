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

# Text file containing playlist URLs
playlist_file_path = 'Youtube_Playlists.txt'

# CSV file path
csv_file_path = f'D:/Master Thesis Work&Code/Code_1.0/User_Event_Database.csv'

# Output log file path
log_file_path = 'download_log.txt'

if not os.path.exists(csv_file_path):
    with open(csv_file_path, 'w', newline='') as csv_file:
        csv_writer = csv.writer(csv_file)
        # Write the header row
        csv_writer.writerow(['Identity', 'User', 'Log_Count', 'Log_Date', 'Play_Duration'])

# Read playlist URLs from the text file
with open(playlist_file_path, 'r') as playlist_file:
    playlist_urls = [line.strip() for line in playlist_file if line.strip()]

# Open log file in append mode so that it appends to the existing log
with open(log_file_path, 'a') as log_file:
    # Iterate through each playlist URL in the file
    for playlist_url in playlist_urls:
        # Create a Playlist object
        playlist = Playlist(playlist_url)
        playlist_length = playlist.length  # Get the total number of videos in the playlist

        # Extract channel (owner) name from the playlist URL
        owner = playlist.owner

        # Create a unique folder for each playlist based on the channel (owner) name
        video_path = f'D:\\Master Thesis Work&Code\\Code_1.0\\venv\\videos\\Playlist\\{owner}'

        if not os.path.exists(video_path):
            os.makedirs(video_path)

        # Start Timer
        start_time = time.time()

        # Create a variable to store the total video length
        total_video_length = 0

        # Iterate through the videos in the playlist, download each one, and get title and upload date
        for index, video in enumerate(playlist.videos, start=1):
            # Choose the stream with the desired resolution and file format (e.g., 720p MP4)
            stream = video.streams.filter(res="720p", file_extension="mp4").first()

            # Download the video to the specific directory
            video_title = video.title.replace('/', '').replace('|', '').replace(':', '')   # Replace '/' with '-'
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
            if not os.path.exists(new_video_path):
                os.rename(downloaded_video_path, new_video_path)
            else:
                os.remove(downloaded_video_path)

            # Write the video information to a CSV file
            with open(csv_file_path, 'a', newline='') as csv_file:
                csv_writer = csv.writer(csv_file)
                csv_writer.writerow([new_video_name, owner, index, upload_date, playing_length])

            # Write the video information to the log file
            log_file.write("\n")
            log_file.write(f"Downloaded video: {video_title}\n")
            log_file.write(f"Video upload date: {upload_date}\n")
            log_file.write(f"Video playing length in minutes/seconds: {round(playing_length // 60)} minutes and {round(playing_length % 60)} seconds\n")
            log_file.write(f"Video owner: {owner}\n")
            log_file.write(f"Video New Name: {new_video_name}\n")

        # End Timer
        end_time = time.time()

        # Calculate the total combined video length in minutes and seconds
        total_minutes = total_video_length // 60
        total_seconds = total_video_length % 60

        log_file.write(f"All videos in the playlist '{playlist_url}' have been downloaded!\n")
        # Download took how much minutes and seconds
        log_file.write("The video download took {} minutes and {} seconds\n".format(round((end_time - start_time) // 60), round((end_time - start_time) % 60)))
        log_file.write("\n" + "="*50 + "\n")  # Separate output for each playlist
