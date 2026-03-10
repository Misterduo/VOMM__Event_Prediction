This is a supplementary explanation of each attached file.

** General Files **

1) User_Event_Database - a csv. copy of the replicated user event database for AFK Arena, extracting events from footage of gameplay from YouTube Footage. 
2) Playlist_Dataset - an Excel file copy of the users and links I have used for AFK Arena, with links to specific playlists on YouTube.
3) 'New-CNN_TrTeVa-234-2024' folder - pickled best "AFK Arena" Event Identification model to predict events from the frames.
4) 'New-CNN_TrTeVa-234-2024.model' folder - "AFK Arena" Event Identification model, with highest accuracy, but noticable overfitting. Example of why we don't rely solely on accuracy as a metric.
5) Check - Excel file, I used to check the results of predictions, cleaning and sequences. Was really useful for debugging and mental checking.
6) 'New-CNN_TrTeVa_76-2024' folder - pickled best "Honkai: Star Rail" Event Identification model to predict events from the frames.
7) 'New-CNN_TrTeVa_76-2024.model' folder - "Honkai: Star Rail" Event Identification model, with highest accuracy, but noticable overfitting. Example of why we don't rely solely on accuracy as a metric.

** Python Scripts **

1) Automatic_Index - automatic script to continiously download, separate into frames, predict, save predictions and delete a video from your system. Used to collect event data, without being present myself for the process (done during work).
2) Automatic_Index_Cut - Same as 'Automatic_Index', but we also cut an image to a desired size we need (so that it is standarized).
3) Check Validation_New - Used to run validation on our models, by visualizing the most probable predictions, and if they are correct.
4) Create Test / Training / Validation Dataset - Used to create standard, same sized images for future model training.
5) Forward_Markov - My script to predict most probable future events using Variable Order Markov Model proposed structure. Used for both all dataset prediction or one player prediction.
6) InBetween_Markov - Used to predict most probable intermediate events, such as one in the future and one in the past - best for debugging of games, not real-time prediction.
7) Model_Creation_Improved - Used to create my image recognition models using TensorFlow. Makes both accuracy-based model, and validation based model.
8) Model_Testing_AND_Prediction_New - Was used to debug and test my model on 10-100 images from a folder, and compare the accuracy by-hand.
9) Reverse_Markov_Rate_Game - Used to visualize the past events for one player, for a given event 'Rate_Game' Variable Order Markov Model
10) Reverse_Markov_Visual_Spending_Spot - Used to visualize the past events using whole database, for a given event 'Spending_Spot' using Variable Order Markov Model
11) Video_Cut_Up_For_Training - simple script I used to cut images for training purposes. No image cut, original size preserved.
11) Video_Cut_Up_For_Training_Incut - simple script I used to cut images for training purposes. Images were cut, based on given pixel value I provided.
12) Youtube Playlist Downloader - Script I used to test automatic downloading of whole YouTube Playlists.
13) Youtube_Downloader - Used to quickly download the videos for training of the model.


** R Scripts **

1) Battle_Events.R - Used to clean and visualize the duration of battles, against log-ins. Unfortunately, the hypothesis was disproved.
2) Plot_Accuracy.R - Used to plot accuracy of the prediction, using different parameters. Graphs afterwards used in the thesis.
3) Clean_For_VOM.R - Used to clean data, before input into the Python Scripts to predict future, past and intermediate events.
4) Plot_Events.R - Used to clean data, visualize it, and create examples of sequences. Mostly used to check the accuracy of data, and that I am creating true values, and not lies.