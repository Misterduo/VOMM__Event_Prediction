from pytube import YouTube
import os
import time

# YouTube video URL
url = "https://www.youtube.com/watch?v=vSsEypuilzk"

# Create a YouTube object
yt = YouTube(url)

# Get the video title
video_title = yt.title
playing_length = yt.length
owner = yt.author

# Get the video's upload date
upload_date = yt.publish_date

# Start Timer
start_time = time.time()
# Choose the stream with the desired resolution and file format (e.g., 720p MP4)
stream = yt.streams.filter(res="720p", file_extension="mp4").first()

# Download the video to a specific directory (replace 'path_to_directory' with your desired directory path)
stream.download(output_path=r'D:\Master Thesis Work&Code\Code_1.0\venv\videos\Test_Run')
# End Timer
end_time = time.time()
# How much minutes and seconds it took to download the video
print("The video download took", round((end_time - start_time) // 60), "minutes and", round((end_time - start_time) % 60), "seconds")
print("Length of the video in minutes/seconds:", round(playing_length // 60), "minutes and", round(playing_length % 60), "seconds")
print("Video downloaded successfully!")

# Define the path to the downloaded video
downloaded_video_path = f'D:\\Master Thesis Work&Code\\Code_1.0\\venv\\videos\\Test_Run\\{video_title}.mp4'

# Define the new name for the video
new_video_name = f"{owner} Video.mp4"

# Rename the file
os.rename(downloaded_video_path, os.path.join(os.path.dirname(downloaded_video_path), new_video_name))

print("Video renamed successfully!")