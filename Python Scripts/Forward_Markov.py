import pandas as pd
from collections import defaultdict
import random
import numpy as np
from joblib import dump, load  # Import dump and load functions from joblib
import time

class VariableOrderMarkovModel:
    def __init__(self, max_actions, order=None, alpha=1, num_events=1):
        self.max_actions = max_actions + num_events - 1  # Increase max_actions by num_events - 1
        self.order = order if order else max_actions + num_events - 1  # Increase order by num_events - 1
        self.alpha = alpha  # Laplace smoothing parameter
        self.model = defaultdict(lambda: defaultdict(int))

    def train(self, sequences):
        for sequence in sequences:
            sequence_length = min(len(sequence), self.max_actions)
            for i in range(sequence_length - self.order):
                context = tuple(sequence[i:i + self.order])
                next_action = sequence[i + self.order]
                self.model[context][next_action] += 1

    def predict(self, context, num_events=1):  # Added num_events parameter
        predictions = []
        for _ in range(num_events):
            next_actions = self.model[context]
            total_actions = sum(next_actions.values()) + self.alpha * len(next_actions)  # Laplace smoothing
            probabilities = {action: (count + self.alpha) / total_actions for action, count in next_actions.items()}
            if probabilities:
                next_action_prediction = max(probabilities, key=probabilities.get)
                predictions.append(next_action_prediction)
                context = context[1:] + (next_action_prediction,)  # Update context for next prediction
            else:
                break
        return predictions

    def _default_dict(self):
        return defaultdict(int)

    def __reduce__(self):
        return (self.__class__, (self.max_actions, self.order, self.alpha))

def train_test_split(sequences, train_ratio=0.7):
    random.shuffle(sequences)
    train_size = int(len(sequences) * train_ratio)
    train_set = sequences[:train_size]
    test_set = sequences[train_size:]
    return train_set, test_set

def preprocess_raw_data(raw_data_file, sequence_length):
    raw_data = pd.read_csv(raw_data_file, sep=',')
    sequences = raw_data['Predicted_Events'].str.split(', ').apply(lambda x: list(map(int, x))).tolist()

    processed_sequences = []
    for sequence in sequences:
        for i in range(len(sequence) - sequence_length + 1):
            processed_sequences.append(sequence[i:i + sequence_length])

    return processed_sequences

if __name__ == "__main__":
    start_time = time.time()
    # Preprocess data
    raw_data_file = "raw_data_2.csv" #All User
    # raw_data_file = "Hippo_User.csv"  # One Long User
    train_ratio = 0.7

    # Preprocess data and split into train and test sets
    sequences = preprocess_raw_data(raw_data_file, 12)
    train_set, test_set = train_test_split(sequences, train_ratio)

    # Train model
    model = VariableOrderMarkovModel(12, 10)
    model.train(train_set)

    your_sequence = [98, 129, 140, 170, 16, 170, 38, 170, 140, 129]  # Custom sequence

    # Predict next actions after context
    context = tuple(your_sequence[-model.order:])  # Use the last `model.order` elements as context
    predicted_actions = model.predict(context, num_events=1)
    if predicted_actions:
        print(f"Predicted next actions after context {context}: {predicted_actions}")
    else:
        print(f"No prediction available for context {context}")

    end_time = time.time()
    total_time = end_time - start_time
    print(f"\nTotal time taken: {total_time} seconds")