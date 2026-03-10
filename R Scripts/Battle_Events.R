# Load the stringr package
library(stringr)
library(ggplot2)
library(dplyr)

# We load the dataset
event_data <- read.csv("D:/Master Thesis Work&Code/Code_1.0/User_Event_Database_Copy_T.csv", sep = ",")


# Function to count commas in a string
count_commas <- function(string) {
  commas <- str_count(string, ",")  # Count the number of commas
  return(commas)
}

# Function to reverse log count values for a specific user
reverse_log_count <- function(data, user_name, log_column) {
  # Filter data for the specific user
  user_data <- data %>%
    filter(User == user_name)
  
  # Get the current log count values for the user
  log_count_values <- user_data[[log_column]]
  
  # Reverse the log count values
  reversed_log_count_values <- rev(log_count_values)
  
  # Replace the original log count values with the reversed values
  data[[log_column]][data$User == user_name] <- reversed_log_count_values
  
  return(data)
}

# Reverse log count values for 'Furry Hippo Gaming'
event_data <- reverse_log_count(event_data, "Furry Hippo Gaming", "Log_Count")

# Reverse log count values for 'Cero'
event_data <- reverse_log_count(event_data, "Cero", "Log_Count")

# Reverse log count values for 'AllesZocker69'
event_data <- reverse_log_count(event_data, "AllesZocker69", "Log_Count")

# Define unique events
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

# Function to count occurrences of index in Predicted_Events column
count_index_occurrences <- function(index, predicted_events) {
  count <- sum(str_count(predicted_events, paste0("\\b", index, "\\b")))
  return(count)
}

# Create a dataframe with event names and their corresponding indices
event_count <- data.frame(Event = unique_events, event_index = 0:(length(unique_events) - 1), stringsAsFactors = FALSE)

# Expand the dataframe to include user, log count, and play duration
event_count_expanded <- event_data %>%
  select(User, Log_Count, Play_Duration, Predicted_Events) %>%
  rowwise() %>%
  do({
    user <- .$User
    log_count <- .$Log_Count
    play_duration <- .$Play_Duration
    predicted_events <- .$Predicted_Events
    counts <- sapply(event_count$event_index, function(index) {
      count_index_occurrences(index, predicted_events)
    })
    data.frame(Event = event_count$Event, User = user, Log_Count = log_count, Play_Duration = play_duration, count = counts)
  }) %>%
  ungroup()

# Summarize the expanded dataframe
event_count_summary <- event_count_expanded %>%
  group_by(Event, User, Log_Count, Play_Duration) %>%
  summarize(count = sum(count), .groups = 'drop')

# Filter to keep only rows where Event is "Battle"
battle_event_summary <- event_count_summary %>%
  filter(Event == "Battle")



# ----------------------------- Single Event Identification -----------------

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

# Create a dataframe with event names and their corresponding indices
unique_event_count <- data.frame(Event = unique_events, event_index = 0:(length(unique_events) - 1), stringsAsFactors = FALSE)

# Function to count occurrences of index in cleaned Predicted_Events column
new_count_index_occurrences <- function(index, predicted_events) {
  count <- sum(str_count(predicted_events, paste0("\\b", index, "\\b")))
  return(count)
}

# Expand the dataframe to include user and log count, and apply the cleaned event counts
unique_event_count_expanded <- event_data %>%
  select(User, Log_Count, Predicted_Events) %>%
  rowwise() %>%
  do({
    user <- .$User
    log_count <- .$Log_Count
    predicted_events <- .$Predicted_Events
    counts <- sapply(unique_event_count$event_index, function(index) {
      new_count_index_occurrences(index, predicted_events)
    })
    data.frame(Event = unique_event_count$Event, User = user, Log_Count = log_count, count = counts)
  }) %>%
  ungroup()

# Summarize the expanded dataframe
unique_event_count_summary <- unique_event_count_expanded %>%
  group_by(Event, User, Log_Count) %>%
  summarize(count = sum(count), .groups = 'drop')

# Filter to keep only rows where Event is "Battle" for unique_event_count_summary
unique_event_battle_summary <- unique_event_count_summary %>%
  filter(Event == "Battle")

# Perform a left join
final_summary <- battle_event_summary %>%
  left_join(unique_event_battle_summary %>% select(User, Log_Count, unique_count = count), by = c("User", "Log_Count"))

# Drop rows where either 'count' or 'unique_count' is zero
final_summary <- final_summary %>%
  filter(count != 0, unique_count != 0)

# Create a new column called 'average_time' by dividing count by unique_count
final_summary <- final_summary %>%
  mutate(average_time = count / unique_count)

# Calculate the average_time for each Log_Count
average_time_summary <- final_summary %>%
  group_by(Log_Count) %>%
  summarize(average_time = mean(average_time), .groups = 'drop')

# Visualize the barplot of average_time per Log_Count
ggplot(average_time_summary, aes(x = factor(Log_Count), y = average_time)) +
  geom_bar(stat = "identity", fill = "skyblue") +
  labs(x = "Log Count", y = "Average Battle Length", title = "Average Time Battle Duration Per Log-In Session") +
  theme_minimal()