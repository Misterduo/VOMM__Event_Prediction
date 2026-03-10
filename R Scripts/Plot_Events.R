# Load the stringr package
library(stringr)
library(ggplot2)
library(dplyr)

# We load the dataset
event_data <- read.csv("D:/Master Thesis Work&Code/Code_1.0/User_Event_Database.csv", sep = ",")
# Function to count commas in a string
count_commas <- function(string) {
  commas <- str_count(string, ",")  # Count the number of commas
  return(commas)
}

# Apply the function to each row of event_data dataframe
event_data$Events_total_full <- sapply(event_data$Predicted_Events, count_commas)

# We create a vector of event names
unique_events <- c(
  "AFK_Timer", "Activate_Union", "Adventure", "Adventure_Choice", "Arena_Of_Heroes", "Arena_Of_Trials",
  "Artifacts", "Ascension_Complete", "Ascension_Details", "Assembly_Of_Heroes", "Attribute_Bonus", "Auto_Battle",
  "Auto_Battle_Progress", "Bag", "Battle", "Battle_History", "Battle_Map", "Battle_Report", "Battle_Statistics",
  "Battle_Wager", "Beginner_Set", "Bootcamp", "Boss_Event", "Bountiful_Reward", "Bounty_Board", "Bounty_Board_LvL",
  "Champion_Bounties", "Card_Sets", "Challenge", "Choose_Opponent", "Chat", "Chest_Of_Wishes", "Cinematic",
  "Cloud_Load", "Cursed_Realm", "Customizable_Bundles", "Customize", "Daily_Deals", "Daily_Reward",
  "Dark_Cloud_Load", "Dark_Forest", "Dark_Yard", "Dark_Yard_Challenge", "Dark_Yard_Formation", "Dark_Yard_Stage",
  "Dark_Yard_Tactical_Screen", "Defeat_Screen", "Defense_Force", "Defense_Force_Hero", "Defense_Force_Rewards",
  "Diamond_Shop", "Dimensional_Deals", "Dreamland_Double", "Engraving_Rewind", "Enroll", "Enroll_Choice",
  "Equipment", "Exit_Screen", "Faction_Choice", "Faction_Details", "Faction_Join", "Fast_Rewards", "Forest_Mania",
  "Formations", "Field_Of_Stars", "Field_Of_Stars_Choice", "Field_Of_Stars_Choice_Pick", "Fight_Of_Fates",
  "Fight_Of_Fates_Battle", "Fight_Of_Fates_Matching", "Fight_Of_Fates_Match_Found", "Friends", "Friend_Info",
  "Furniture_Wishlist", "Furniture_New", "Gear_Activated", "Gear_Enhancement", "Gear_Resonance", "Gold_Spending",
  "Ghoulish_Collection", "Ghoulish_Display", "Ghoulish_Display_Item", "Ghoulish_Gallery", "Global_Event",
  "Global_Guilds", "Guild_Grounds", "Haunting_Dreamscape", "Haunting_Dreamscape_Achievements",
  "Haunting_Dreamscape_Challenge_End", "Haunting_Dreamscape_Field", "Haunting_Dreamscape_Info",
  "Haunting_Dreamscape_New_Chapter", "Haunting_Dreamscape_Talents", "Haunting_Dreamscape_Victory_Hero",
  "Haunting_Dreamscape_Victory_Talent", "Hellscape", "Hellscape_Rewards", "Hero_Buy", "Hero_Collection",
  "Hero_Customize", "Hero_Screen", "Hero_Stats", "Hero_Story_Reward", "Hero_Summon", "Heroes_For_Hire",
  "Heroes_Of_Esperia", "Heroic_Rewards", "Heroic_Ship", "Hot_Heroes", "Hunter_Intel", "Hunting_Rewards",
  "Hunting_Support", "Individual_Rewards", "Inn_Invite", "Item_Use", "Judgment_Decree", "King_Tower",
  "King_Tower_Enter", "King_Tower_V2", "Labyrinth_Choice", "Labyrinth_Mode", "Labyrinth_Start", "Leaderboard",
  "Legacy_Of_Grit", "Legacy_Of_Grit_Info", "Legends_Championship", "Letter", "Library", "Library_V2", "Loading",
  "Mailbox", "Main_Screen", "Main_Screen_Load", "Mercenaries", "Midwinter_Festivities", "Modify_Team",
  "Monthly_Card", "Monthly_Deals", "Mystic_Cage", "New_Chapter", "New_Character", "New_Furniture_Item",
  "Next_Boss", "Noble_Society", "Noble_Tavern", "Open_Form", "Pay_To_Win_Bundle", "Peaks_Of_Time", "Place_Beast",
  "Player_Level_Up", "Player_Details", "Peak_Stage_Screen", "Quest_Board", "Ranhorn", "Rate_Game", "Realm_Avatar",
  "Realm_Badge", "Realm_of_Exploration", "Realm_of_Exploration_Next_Floor", "Realm_Portraits",
  "Recommend_Avatar_Furniture", "Record", "Recycle_Furniture", "Redemption_Code", "Reinforcements", "Replay",
  "Reset_Hero", "Resonating_Crystal", "Resource_Acquisition", "Retire_Hero", "Reward_Screen", "Room_Attributes",
  "Scramble_Intel", "Settings", "Sirens_Guide", "Sirens_Rewards", "Sirens_Song", "Skill", "Skill_Level_Up",
  "Smart_Selections", "Soldiers_Supplies", "Soren", "Spending_Spot", "Stage_Screen", "Stage_Progression_Ladder",
  "Stargazer_Hero", "Stargazing_Room", "Store", "Subscription", "Summon_Switch", "Switch_Server", "Tactical_Screen",
  "Temp_Event", "Temp_Relic_Reward", "Temple_Of_Ascension", "Temple_Of_Time", "Temporal_Feedback",
  "Temporal_Feedback_Reward", "Temporal_Leaderboard", "Temporal_Rift", "Temporal_Rift_Armillary",
  "Temporal_Rift_Beacon", "Temporal_Rift_Beacon_Effects", "Temporal_Rift_Boss", "Temporal_Rift_Story",
  "The_Conch_Collector", "The_Dreamy_Garden", "The_Dreamy_Garden_Quest", "The_Elder_Tree", "The_Hunting_Fields",
  "The_Lost_Sigils", "The_Oak_Inn", "Thrilling_Voyage", "Time_Summon", "Treasure_Scramble", "Treasure_Trove",
  "Trial_Character", "Twenty_Level", "Twisted_Realm", "Vault_Of_Time", "Victory_Screen", "VIP_Rewards",
  "Visiting_Merchants", "Voyage_Of_Wonders", "Voyager_Set", "Wall_Of_Legends", "Wardrobe", "Weekly_Deals",
  "Winter_Warriors", "Wishlist", "Workshop", "World_Map", "Wrizz", "Your_Friends_Progress"
)

# We create a dataframe with "Event" column and initialize "count" column with zeros
event_count <- data.frame(Event = unique_events, count = 0)
# Add event_index column
event_count <- event_count %>%
  mutate(event_index = row_number() - 1)

# We view the first few rows of the dataframe
head(event_count)

# Function to count occurrences of index in Predicted_Events column
count_index_occurrences <- function(index, predicted_events) {
  count <- sum(str_count(predicted_events, paste0("\\b", index, "\\b")))
  return(count)
}

# Apply the function to each row of event_count dataframe
event_count$count <- mapply(count_index_occurrences, event_count$event_index, list(event_data$Predicted_Events))

# We order the event_count dataframe by count in descending order and select the top 10 events
top_events <- event_count[order(event_count$count, decreasing = TRUE), ][1:10, ]

# Total number of events
total_events <- sum(event_count$count)

# We add percentage of total to the top_events dataframe
top_events$percentage <- (top_events$count / total_events) * 100

# We create a bar plot
ggplot(top_events, aes(x = reorder(Event, count), y = count)) +
  geom_bar(stat = "identity", fill = "skyblue") +
  geom_text(aes(label = paste0(round(percentage, 1), "%")), hjust = -0.1, vjust = 0.5, size = 3) + # Add percentage labels
  coord_flip() +
  labs(x = "Event", y = "Count", title = "Top 10 Events by Count") +
  theme_minimal() +
  # Add total number of events as a subtitle
  theme(plot.subtitle = element_text(hjust = 0.5, size = 10, face = "italic")) +
  labs(subtitle = paste("Total Events:", total_events))

# ----------------------------- Single Event Identification -----------------

# Now, we remove duplicate values of the given event, and only consider a singular event without length
# Function to clean predicted events
clean_predicted_events <- function(events) {
  
  events <- gsub("\\[|\\]", "", events)
  
  # Split the string into individual numbers
  numbers <- unlist(strsplit(events, ", "))
  cleaned_numbers <- c()
  
  # Iterate over the numbers
  for (i in 1:length(numbers)) {
    # Add the first number
    if (i == 1) {
      cleaned_numbers <- c(cleaned_numbers, numbers[i])
    } else {
      # Check if the current number is different from the previous one
      if (numbers[i] != cleaned_numbers[length(cleaned_numbers)]) {
        # If different, add to the list
        cleaned_numbers <- c(cleaned_numbers, numbers[i])
      }
    }
  }
  
  # Concatenate the cleaned numbers into a string
  cleaned_events <- paste(cleaned_numbers, collapse = ", ")
  return(cleaned_events)
}

# Apply the function to the Predicted_Events column
event_data$Predicted_Events <- sapply(event_data$Predicted_Events, clean_predicted_events)

# Function to count commas in a string and add 1
count_commas_plus_one <- function(string) {
  commas <- str_count(string, ",") + 1  # Count the number of commas and add 1
  return(commas)
}

# Apply the function to each row of event_data dataframe
event_data$Events_total_unique <- sapply(event_data$Predicted_Events, count_commas_plus_one)

# ------------------------ Count of singular events ----------------------

# We repeat the process, to see the count of events
# Function to count occurrences of index in Predicted_Events column
new_count_index_occurrences <- function(index, predicted_events) {
  count <- sum(str_count(predicted_events, paste0("\\b", index, "\\b")))
  return(count)
}

# Apply the function to each row of event_count dataframe
event_count$count <- mapply(new_count_index_occurrences, event_count$event_index, list(event_data$Predicted_Events))

# We order the event_count dataframe by count in descending order and select the top 10 events
top_events <- event_count[order(event_count$count, decreasing = TRUE), ][1:10, ]

# Total number of events
total_events <- sum(event_count$count)

# We add percentage of total to the top_events dataframe
top_events$percentage <- (top_events$count / total_events) * 100

# We create a bar plot
ggplot(top_events, aes(x = reorder(Event, count), y = count)) +
  geom_bar(stat = "identity", fill = "skyblue") +
  geom_text(aes(label = paste0(round(percentage, 1), "%")), hjust = -0.1, vjust = 0.5, size = 3) + # Add percentage labels
  coord_flip() +
  labs(x = "Event", y = "Count", title = "Top 10 Events by Count") +
  theme_minimal() +
  # Add total number of events as a subtitle
  theme(plot.subtitle = element_text(hjust = 0.5, size = 10, face = "italic")) +
  labs(subtitle = paste("Total Events:", total_events))

# Save as new CSV file
write.csv(event_data, file = "D:/Master Thesis Work&Code/Code_1.0/User_Event_Database_Check.csv", row.names = FALSE)

# ----------------------------- Frequency Count 11 -----------------------------

event_data_11 <- event_data[event_data$Events_total_unique >= 11, ]

# Here, we try to find the unique frequency of the sequences that appear in the dataset
compute_sequence_frequencies_df <- function(sequence, l) {
  # Split the sequence into overlapping subsequences of length l
  subsequences <- embed(sequence, l)
  
  # Convert each row of subsequences matrix to a string
  subsequences <- apply(subsequences, 1, paste, collapse = "|")
  
  # Count the frequencies of each subsequence
  frequencies <- table(subsequences)
  
  # Create dataframe from frequencies
  result_df <- data.frame(
    Sequence_combination = names(frequencies),
    Frequency = as.numeric(frequencies),
    stringsAsFactors = FALSE
  )
  
  return(result_df)
}

# Create a new dataframe to store the results
result_df <- data.frame(Sequence_combination = character(),
                        Frequency = numeric(),
                        stringsAsFactors = FALSE)

# Apply the function to each row of the dataframe and aggregate the results
l <- 11
for (row in 1:nrow(event_data_11)) {
  sequence <- unlist(strsplit(event_data_11$Predicted_Events[row], ", "))
  frequencies <- compute_sequence_frequencies_df(sequence, l)
  result_df <- rbind(result_df, frequencies)
}

# Aggregate frequencies across all rows
result_df <- aggregate(Frequency ~ Sequence_combination, data = result_df, FUN = sum)

# Save the dataframe to a file
write.csv(result_df, file = paste0("D:/Master Thesis Work&Code/Code_1.0/User_Event_Database_Sequence_", l, ".csv"), row.names = FALSE)


# ----------------------------- Frequency Count 10 -----------------------------

event_data_10 <- event_data[event_data$Events_total_unique >= 10, ]

# Here, we try to find the unique frequency of the sequences that appear in the dataset
compute_sequence_frequencies_df <- function(sequence, l) {
  # Split the sequence into overlapping subsequences of length l
  subsequences <- embed(sequence, l)
  
  # Convert each row of subsequences matrix to a string
  subsequences <- apply(subsequences, 1, paste, collapse = "|")
  
  # Count the frequencies of each subsequence
  frequencies <- table(subsequences)
  
  # Create dataframe from frequencies
  result_df <- data.frame(
    Sequence_combination = names(frequencies),
    Frequency = as.numeric(frequencies),
    stringsAsFactors = FALSE
  )
  
  return(result_df)
}

# Create a new dataframe to store the results
result_df <- data.frame(Sequence_combination = character(),
                        Frequency = numeric(),
                        stringsAsFactors = FALSE)

# Apply the function to each row of the dataframe and aggregate the results
l <- 10
for (row in 1:nrow(event_data_10)) {
  sequence <- unlist(strsplit(event_data_10$Predicted_Events[row], ", "))
  frequencies <- compute_sequence_frequencies_df(sequence, l)
  result_df <- rbind(result_df, frequencies)
}

# Aggregate frequencies across all rows
result_df <- aggregate(Frequency ~ Sequence_combination, data = result_df, FUN = sum)

# Save the dataframe to a file
write.csv(result_df, file = paste0("D:/Master Thesis Work&Code/Code_1.0/User_Event_Database_Sequence_", l, ".csv"), row.names = FALSE)


# ----------------------------- Frequency Count 8 -----------------------------

event_data_8 <- event_data[event_data$Events_total_unique >= 8, ]

# Here, we try to find the unique frequency of the sequences that appear in the dataset
compute_sequence_frequencies_df <- function(sequence, l) {
  # Split the sequence into overlapping subsequences of length l
  subsequences <- embed(sequence, l)
  
  # Convert each row of subsequences matrix to a string
  subsequences <- apply(subsequences, 1, paste, collapse = "|")
  
  # Count the frequencies of each subsequence
  frequencies <- table(subsequences)
  
  # Create dataframe from frequencies
  result_df <- data.frame(
    Sequence_combination = names(frequencies),
    Frequency = as.numeric(frequencies),
    stringsAsFactors = FALSE
  )
  
  return(result_df)
}

# Create a new dataframe to store the results
result_df <- data.frame(Sequence_combination = character(),
                        Frequency = numeric(),
                        stringsAsFactors = FALSE)

# Apply the function to each row of the dataframe and aggregate the results
l <- 8
for (row in 1:nrow(event_data_8)) {
  sequence <- unlist(strsplit(event_data_8$Predicted_Events[row], ", "))
  frequencies <- compute_sequence_frequencies_df(sequence, l)
  result_df <- rbind(result_df, frequencies)
}

# Aggregate frequencies across all rows
result_df <- aggregate(Frequency ~ Sequence_combination, data = result_df, FUN = sum)

# Save the dataframe to a file
write.csv(result_df, file = paste0("D:/Master Thesis Work&Code/Code_1.0/User_Event_Database_Sequence_", l, ".csv"), row.names = FALSE)


# ----------------------------- Frequency Count 3 -----------------------------

# Here, we try to find the unique frequency of the sequences that appear in the dataset
compute_sequence_frequencies_df <- function(sequence, l) {
  # Split the sequence into overlapping subsequences of length l
  subsequences <- embed(sequence, l)
  
  # Convert each row of subsequences matrix to a string
  subsequences <- apply(subsequences, 1, paste, collapse = "|")
  
  # Count the frequencies of each subsequence
  frequencies <- table(subsequences)
  
  # Create dataframe from frequencies
  result_df <- data.frame(
    Sequence_combination = names(frequencies),
    Frequency = as.numeric(frequencies),
    stringsAsFactors = FALSE
  )
  
  return(result_df)
}

# Create a new dataframe to store the results
result_df <- data.frame(Sequence_combination = character(),
                        Frequency = numeric(),
                        stringsAsFactors = FALSE)

# Apply the function to each row of the dataframe and aggregate the results
l <- 3
for (row in 1:nrow(event_data)) {
  sequence <- unlist(strsplit(event_data$Predicted_Events[row], ", "))
  frequencies <- compute_sequence_frequencies_df(sequence, l)
  result_df <- rbind(result_df, frequencies)
}

# Aggregate frequencies across all rows
result_df <- aggregate(Frequency ~ Sequence_combination, data = result_df, FUN = sum)

# Save the dataframe to a file
write.csv(result_df, file = paste0("D:/Master Thesis Work&Code/Code_1.0/User_Event_Database_Sequence_", l, ".csv"), row.names = FALSE)

# ----------------------------- Frequency Count 2 -----------------------------

# Here, we try to find the unique frequency of the sequences that appear in the dataset
compute_sequence_frequencies_df <- function(sequence, l) {
  # Split the sequence into overlapping subsequences of length l
  subsequences <- embed(sequence, l)
  
  # Convert each row of subsequences matrix to a string
  subsequences <- apply(subsequences, 1, paste, collapse = "|")
  
  # Count the frequencies of each subsequence
  frequencies <- table(subsequences)
  
  # Create dataframe from frequencies
  result_df <- data.frame(
    Sequence_combination = names(frequencies),
    Frequency = as.numeric(frequencies),
    stringsAsFactors = FALSE
  )
  
  return(result_df)
}

# Create a new dataframe to store the results
result_df <- data.frame(Sequence_combination = character(),
                        Frequency = numeric(),
                        stringsAsFactors = FALSE)

# Apply the function to each row of the dataframe and aggregate the results
l <- 2
for (row in 1:nrow(event_data)) {
  sequence <- unlist(strsplit(event_data$Predicted_Events[row], ", "))
  frequencies <- compute_sequence_frequencies_df(sequence, l)
  result_df <- rbind(result_df, frequencies)
}

# Aggregate frequencies across all rows
result_df <- aggregate(Frequency ~ Sequence_combination, data = result_df, FUN = sum)

# Save the dataframe to a file
write.csv(result_df, file = paste0("D:/Master Thesis Work&Code/Code_1.0/User_Event_Database_Sequence_", l, ".csv"), row.names = FALSE)

# ----------------------------- Frequency Count 1 -----------------------------

# Here, we try to find the unique frequency of the sequences that appear in the dataset
compute_sequence_frequencies_df <- function(sequence, l) {
  # Split the sequence into overlapping subsequences of length l
  subsequences <- embed(sequence, l)
  
  # Convert each row of subsequences matrix to a string
  subsequences <- apply(subsequences, 1, paste, collapse = "|")
  
  # Count the frequencies of each subsequence
  frequencies <- table(subsequences)
  
  # Create dataframe from frequencies
  result_df <- data.frame(
    Sequence_combination = names(frequencies),
    Frequency = as.numeric(frequencies),
    stringsAsFactors = FALSE
  )
  
  return(result_df)
}

# Create a new dataframe to store the results
result_df <- data.frame(Sequence_combination = character(),
                        Frequency = numeric(),
                        stringsAsFactors = FALSE)

# Apply the function to each row of the dataframe and aggregate the results
l <- 1
for (row in 1:nrow(event_data)) {
  sequence <- unlist(strsplit(event_data$Predicted_Events[row], ", "))
  frequencies <- compute_sequence_frequencies_df(sequence, l)
  result_df <- rbind(result_df, frequencies)
}

# Aggregate frequencies across all rows
result_df <- aggregate(Frequency ~ Sequence_combination, data = result_df, FUN = sum)

# Save the dataframe to a file
write.csv(result_df, file = paste0("D:/Master Thesis Work&Code/Code_1.0/User_Event_Database_Sequence_", l, ".csv"), row.names = FALSE)

# ----------------------------- Frequency Per User | l = 3 -----------------------------

compute_sequence_frequencies_df <- function(sequence, l) {
  # Split the sequence into overlapping subsequences of length l
  subsequences <- embed(sequence, l)
  
  # Convert each row of subsequences matrix to a string
  subsequences <- apply(subsequences, 1, paste, collapse = "|")
  
  # Count the frequencies of each subsequence
  frequencies <- table(subsequences)
  
  # Create dataframe from frequencies
  result_df <- data.frame(
    Sequence_combination = names(frequencies),
    Frequency = as.numeric(frequencies),
    stringsAsFactors = FALSE
  )
  
  return(result_df)
}

# Create a new dataframe to store the results by user
result_by_user_df <- data.frame(User = character(),
                                Sequence_combination = character(),
                                Frequency = numeric(),
                                stringsAsFactors = FALSE)

# Apply the function to each row of the dataframe and aggregate the results by user
l <- 3
for (row in 1:nrow(event_data)) {
  sequence <- unlist(strsplit(event_data$Predicted_Events[row], ", "))
  frequencies <- compute_sequence_frequencies_df(sequence, l)
  frequencies$User <- event_data$User[row]
  result_by_user_df <- rbind(result_by_user_df, frequencies)
}

# Aggregate frequencies across all rows for each user
result_by_user_df <- aggregate(Frequency ~ User + Sequence_combination, data = result_by_user_df, FUN = sum)

# Save the dataframe to a file
write.csv(result_by_user_df, file = paste0("D:/Master Thesis Work&Code/Code_1.0/User_Event_Database_User_Sequence_", l, ".csv"), row.names = FALSE)

# ----------------------------- Frequency Per User | l = 2 -----------------------------

compute_sequence_frequencies_df <- function(sequence, l) {
  # Split the sequence into overlapping subsequences of length l
  subsequences <- embed(sequence, l)
  
  # Convert each row of subsequences matrix to a string
  subsequences <- apply(subsequences, 1, paste, collapse = "|")
  
  # Count the frequencies of each subsequence
  frequencies <- table(subsequences)
  
  # Create dataframe from frequencies
  result_df <- data.frame(
    Sequence_combination = names(frequencies),
    Frequency = as.numeric(frequencies),
    stringsAsFactors = FALSE
  )
  
  return(result_df)
}

# Create a new dataframe to store the results by user
result_by_user_df <- data.frame(User = character(),
                                Sequence_combination = character(),
                                Frequency = numeric(),
                                stringsAsFactors = FALSE)

# Apply the function to each row of the dataframe and aggregate the results by user
l <- 2
for (row in 1:nrow(event_data)) {
  sequence <- unlist(strsplit(event_data$Predicted_Events[row], ", "))
  frequencies <- compute_sequence_frequencies_df(sequence, l)
  frequencies$User <- event_data$User[row]
  result_by_user_df <- rbind(result_by_user_df, frequencies)
}

# Aggregate frequencies across all rows for each user
result_by_user_df <- aggregate(Frequency ~ User + Sequence_combination, data = result_by_user_df, FUN = sum)

# Save the dataframe to a file
write.csv(result_by_user_df, file = paste0("D:/Master Thesis Work&Code/Code_1.0/User_Event_Database_User_Sequence_", l, ".csv"), row.names = FALSE)