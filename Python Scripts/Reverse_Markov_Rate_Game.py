import matplotlib
matplotlib.use('TkAgg')  # Set the Matplotlib backend to TkAgg
import networkx as nx

import pandas as pd
from collections import defaultdict
import random
import numpy as np
from joblib import dump, load  # Import dump and load functions from joblib
import time
import matplotlib.pyplot as plt
from collections import Counter

class ReverseVariableOrderMarkovModel:
    def __init__(self, max_actions, order=None, alpha=1):
        self.max_actions = max_actions
        self.order = order if order else max_actions
        self.alpha = alpha  # Laplace smoothing parameter
        self.model = defaultdict(lambda: defaultdict(int))

    def train(self, sequences):
        for sequence in sequences:
            sequence_length = min(len(sequence), self.max_actions)
            for i in range(self.order, sequence_length):
                context = tuple(sequence[i - self.order:i])
                next_action = sequence[i]
                self.model[next_action][context] += 1

    def predict(self, target_action):
        contexts = self.model[target_action]
        total_contexts = sum(contexts.values()) + self.alpha * len(contexts)  # Laplace smoothing
        probabilities = {context: (count + self.alpha) / total_contexts for context, count in contexts.items()}
        return probabilities

    def _default_dict(self):
        return defaultdict(int)

    def __reduce__(self):
        return (self.__class__, (self.max_actions, self.order, self.alpha))

def preprocess_raw_data(raw_data_file, sequence_length):
    raw_data = pd.read_csv(raw_data_file, sep=',')
    sequences = raw_data['Predicted_Events'].str.split(', ').apply(lambda x: list(map(int, x))).tolist()

    processed_sequences = []
    for sequence in sequences:
        for i in range(len(sequence) - sequence_length + 1):
            processed_sequences.append(sequence[i:i + sequence_length])

    return processed_sequences

def train_test_split(sequences, train_ratio=0.7):
    random.shuffle(sequences)
    train_size = int(len(sequences) * train_ratio)
    train_set = sequences[:train_size]
    test_set = sequences[train_size:]
    return train_set, test_set


def map_numeric_to_name(sequence, mapping):
    return [mapping[event] for event in sequence]

def visualize_sequences(top_sequences, your_action, event_mapping):
    G = nx.DiGraph()

    # Aggregate all sequences into a single graph
    for sequence, _ in top_sequences:
        sequence_mapped = map_numeric_to_name(sequence, event_mapping)
        for i in range(len(sequence_mapped)):
            source = sequence_mapped[i]
            target = sequence_mapped[i + 1] if i < len(sequence_mapped) - 1 else event_mapping[your_action]
            if G.has_edge(source, target):
                # Increment weight if edge exists
                G[source][target]['weight'] += 1
            else:
                # Add new edge with weight 1
                G.add_edge(source, target, weight=1)

    # Get node sizes based on event frequency
    node_counts = Counter([event_mapping[node] for sequence, _ in top_sequences for node in sequence + (your_action,)])
    node_sizes = [node_counts[node] * 700 for node in G.nodes()]

    # Draw graph
    plt.figure(figsize=(12, 8))
    pos = nx.spring_layout(G, seed=42, k=6)  # Increase k to spread nodes apart

    # Determine edge colors
    edge_colors = []
    for source, target in G.edges():
        if source == "Rate_Game" or target == "Rate_Game":
            edge_colors.append('green')
        else:
            edge_colors.append('darkblue')

    # Draw nodes with dark red color
    nx.draw(G, pos, with_labels=False, node_size=node_sizes, node_color='darkred', edge_color=edge_colors, arrowsize=20)

    # Add text with a light-gray background
    for node, (x, y) in pos.items():
        plt.text(x, y, s=node, horizontalalignment='center', verticalalignment='center', fontsize=8,
                 fontweight='bold', bbox=dict(facecolor='lightgray', edgecolor='none', boxstyle='round,pad=0.3'))

    # Add counts below nodes
    for node, (x, y) in pos.items():
        plt.text(x, y - 0.065, str(node_counts.get(node, 0)), horizontalalignment='center', color='darkgray',
                 fontsize=10, fontweight='bold')

    plt.title('Cascading Sequence Visualization')
    plt.show()

if __name__ == "__main__":
    # Preprocess data
    # raw_data_file = "raw_data_2.csv" #All User
    raw_data_file = "Rimembrati_User_New.csv"  # One Long User
    train_ratio = 0.7
    start_time = time.time()

    # Preprocess data and split into train and test sets
    sequences = preprocess_raw_data(raw_data_file, 10)
    train_set, test_set = train_test_split(sequences, train_ratio)

    # Train model
    reverse_model = ReverseVariableOrderMarkovModel(10, 9)
    reverse_model.train(train_set)

    your_action = 154  # Custom action to predict context

    ##TOP EVENTS 1
    # # Predict context given action
    # predicted_probabilities = reverse_model.predict(your_action)
    # if predicted_probabilities:
    #     predicted_context = max(predicted_probabilities, key=predicted_probabilities.get)
    #     print(f"Predicted context for action {your_action}: {predicted_context}")
    # else:
    #     print(f"No prediction available for action {your_action}")

#------------------------------------------------
    ##TOP EVENTS 10
    # # Predict context given action
    # predicted_probabilities = reverse_model.predict(your_action)
    # if predicted_probabilities:
    #     sorted_probabilities = sorted(predicted_probabilities.items(), key=lambda x: x[1], reverse=True)[:10]
    #     print(f"Top 10 possible sequences for action {your_action}:")
    #     for context, probability in sorted_probabilities:
    #         print(f"Sequence: {context}, Probability: {probability}")
    # else:
    #     print(f"No prediction available for action {your_action}")

#---------------------------------------------

    # Predict context given action
    predicted_probabilities = reverse_model.predict(your_action)
    if predicted_probabilities:
        sorted_probabilities = sorted(predicted_probabilities.items(), key=lambda x: x[1], reverse=True)[:10]
        print(f"Top 10 possible sequences for action {your_action}:")
        for context, probability in sorted_probabilities:
            print(f"Sequence (Probability: {probability}): {context}")

        # Define mapping from numeric event codes to their full names
        event_mapping = {
            0: "AFK_Timer",
            1: "Activate_Union",
            2: "Adventure",
            3: "Adventure_Choice",
            4: "Arena_Of_Heroes",
            5: "Arena_Of_Trials",
            6: "Artifacts",
            7: "Ascension_Complete",
            8: "Ascension_Details",
            9: "Assembly_Of_Heroes",
            10: "Attribute_Bonus",
            11: "Auto_Battle",
            12: "Auto_Battle_Progress",
            13: "Bag",
            14: "Battle",
            15: "Battle_History",
            16: "Battle_Map",
            17: "Battle_Report",
            18: "Battle_Statistics",
            19: "Battle_Wager",
            20: "Beginner_Set",
            21: "Bootcamp",
            22: "Boss_Event",
            23: "Bountiful_Reward",
            24: "Bounty_Board",
            25: "Bounty_Board_LvL",
            26: "Champion_Bounties",
            27: "Card_Sets",
            28: "Challenge",
            29: "Choose_Opponent",
            30: "Chat",
            31: "Chest_Of_Wishes",
            32: "Cinematic",
            33: "Cloud_Load",
            34: "Cursed_Realm",
            35: "Customizable_Bundles",
            36: "Customize",
            37: "Daily_Deals",
            38: "Daily_Reward",
            39: "Dark_Cloud_Load",
            40: "Dark_Forest",
            41: "Dark_Yard",
            42: "Dark_Yard_Challenge",
            43: "Dark_Yard_Formation",
            44: "Dark_Yard_Stage",
            45: "Dark_Yard_Tactical_Screen",
            46: "Defeat_Screen",
            47: "Defense_Force",
            48: "Defense_Force_Hero",
            49: "Defense_Force_Rewards",
            50: "Diamond_Shop",
            51: "Dimensional_Deals",
            52: "Dreamland_Double",
            53: "Engraving_Rewind",
            54: "Enroll",
            55: "Enroll_Choice",
            56: "Equipment",
            57: "Exit_Screen",
            58: "Faction_Choice",
            59: "Faction_Details",
            60: "Faction_Join",
            61: "Fast_Rewards",
            62: "Forest_Mania",
            63: "Formations",
            64: "Field_Of_Stars",
            65: "Field_Of_Stars_Choice",
            66: "Field_Of_Stars_Choice_Pick",
            67: "Fight_Of_Fates",
            68: "Fight_Of_Fates_Battle",
            69: "Fight_Of_Fates_Matching",
            70: "Fight_Of_Fates_Match_Found",
            71: "Friends",
            72: "Friend_Info",
            73: "Furniture_Wishlist",
            74: "Furniture_New",
            75: "Gear_Activated",
            76: "Gear_Enhancement",
            77: "Gear_Resonance",
            78: "Gold_Spending",
            79: "Ghoulish_Collection",
            80: "Ghoulish_Display",
            81: "Ghoulish_Display_Item",
            82: "Ghoulish_Gallery",
            83: "Global_Event",
            84: "Global_Guilds",
            85: "Guild_Grounds",
            86: "Haunting_Dreamscape",
            87: "Haunting_Dreamscape_Achievements",
            88: "Haunting_Dreamscape_Challenge_End",
            89: "Haunting_Dreamscape_Field",
            90: "Haunting_Dreamscape_Info",
            91: "Haunting_Dreamscape_New_Chapter",
            92: "Haunting_Dreamscape_Talents",
            93: "Haunting_Dreamscape_Victory_Hero",
            94: "Haunting_Dreamscape_Victory_Talent",
            95: "Hellscape",
            96: "Hellscape_Rewards",
            97: "Hero_Buy",
            98: "Hero_Collection",
            99: "Hero_Customize",
            100: "Hero_Screen",
            101: "Hero_Stats",
            102: "Hero_Story_Reward",
            103: "Hero_Summon",
            104: "Heroes_For_Hire",
            105: "Heroes_Of_Esperia",
            106: "Heroic_Rewards",
            107: "Heroic_Ship",
            108: "Hot_Heroes",
            109: "Hunter_Intel",
            110: "Hunting_Rewards",
            111: "Hunting_Support",
            112: "Individual_Rewards",
            113: "Inn_Invite",
            114: "Item_Use",
            115: "Judgment_Decree",
            116: "King_Tower",
            117: "King_Tower_Enter",
            118: "King_Tower_V2",
            119: "Labyrinth_Choice",
            120: "Labyrinth_Mode",
            121: "Labyrinth_Start",
            122: "Leaderboard",
            123: "Legacy_Of_Grit",
            124: "Legacy_Of_Grit_Info",
            125: "Legends_Championship",
            126: "Letter",
            127: "Library",
            128: "Library_V2",
            129: "Loading",
            130: "Mailbox",
            131: "Main_Screen",
            132: "Main_Screen_Load",
            133: "Mercenaries",
            134: "Midwinter_Festivities",
            135: "Modify_Team",
            136: "Monthly_Card",
            137: "Monthly_Deals",
            138: "Mystic_Cage",
            139: "New_Chapter",
            140: "New_Character",
            141: "New_Furniture_Item",
            142: "Next_Boss",
            143: "Noble_Society",
            144: "Noble_Tavern",
            145: "Open_Form",
            146: "Pay_To_Win_Bundle",
            147: "Peaks_Of_Time",
            148: "Place_Beast",
            149: "Player_Level_Up",
            150: "Player_Details",
            151: "Peak_Stage_Screen",
            152: "Quest_Board",
            153: "Ranhorn",
            154: "Rate_Game",
            155: "Realm_Avatar",
            156: "Realm_Badge",
            157: "Realm_of_Exploration",
            158: "Realm_of_Exploration_Next_Floor",
            159: "Realm_Portraits",
            160: "Recommend_Avatar_Furniture",
            161: "Record",
            162: "Recycle_Furniture",
            163: "Redemption_Code",
            164: "Reinforcements",
            165: "Replay",
            166: "Reset_Hero",
            167: "Resonating_Crystal",
            168: "Resource_Acquisition",
            169: "Retire_Hero",
            170: "Reward_Screen",
            171: "Room_Attributes",
            172: "Scramble_Intel",
            173: "Settings",
            174: "Sirens_Guide",
            175: "Sirens_Rewards",
            176: "Sirens_Song",
            177: "Skill",
            178: "Skill_Level_Up",
            179: "Smart_Selections",
            180: "Soldiers_Supplies",
            181: "Soren",
            182: "Spending_Spot",
            183: "Stage_Screen",
            184: "Stage_Progression_Ladder",
            185: "Stargazer_Hero",
            186: "Stargazing_Room",
            187: "Store",
            188: "Subscription",
            189: "Summon_Switch",
            190: "Switch_Server",
            191: "Tactical_Screen",
            192: "Temp_Event",
            193: "Temp_Relic_Reward",
            194: "Temple_Of_Ascension",
            195: "Temple_Of_Time",
            196: "Temporal_Feedback",
            197: "Temporal_Feedback_Reward",
            198: "Temporal_Leaderboard",
            199: "Temporal_Rift",
            200: "Temporal_Rift_Armillary",
            201: "Temporal_Rift_Beacon",
            202: "Temporal_Rift_Beacon_Effects",
            203: "Temporal_Rift_Boss",
            204: "Temporal_Rift_Story",
            205: "The_Conch_Collector",
            206: "The_Dreamy_Garden",
            207: "The_Dreamy_Garden_Quest",
            208: "The_Elder_Tree",
            209: "The_Hunting_Fields",
            210: "The_Lost_Sigils",
            211: "The_Oak_Inn",
            212: "Thrilling_Voyage",
            213: "Time_Summon",
            214: "Treasure_Scramble",
            215: "Treasure_Trove",
            216: "Trial_Character",
            217: "Twenty_Level",
            218: "Twisted_Realm",
            219: "Vault_Of_Time",
            220: "Victory_Screen",
            221: "VIP_Rewards",
            222: "Visiting_Merchants",
            223: "Voyage_Of_Wonders",
            224: "Voyager_Set",
            225: "Wall_Of_Legends",
            226: "Wardrobe",
            227: "Weekly_Deals",
            228: "Winter_Warriors",
            229: "Wishlist",
            230: "Workshop",
            231: "World_Map",
            232: "Wrizz",
            233: "Your_Friends_Progress"
        }

        # Visualize sequences with mapped event names
        visualize_sequences(sorted_probabilities, your_action, event_mapping)
    else:
        print(f"No prediction available for action {your_action}")

    end_time = time.time()
    total_time = end_time - start_time
    print(f"\nTotal time taken: {total_time} seconds")