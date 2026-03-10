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

if __name__ == "__main__":
    start_time = time.time()
    # Preprocess data
    # raw_data_file = "raw_data_2.csv" #All User
    raw_data_file = "Hippo_User.csv"  # One Long User
    train_ratio = 0.7

    # Preprocess data and split into train and test sets
    sequences = preprocess_raw_data(raw_data_file, 12)
    train_set, test_set = train_test_split(sequences, train_ratio)

    # Train forward model
    forward_model = VariableOrderMarkovModel(12, 10)
    forward_model.train(train_set)

    # Train reverse model
    reverse_model = ReverseVariableOrderMarkovModel(10, 9)
    reverse_model.train(train_set)

    target_event = 129  # Custom action to predict context
    num_top_pairs = 5

    # Predict context given action (reverse model)
    past_events_probabilities = reverse_model.predict(target_event)
    sorted_past_events = sorted(past_events_probabilities.items(), key=lambda x: x[1], reverse=True)[:num_top_pairs]

    # Predict next actions after context (forward model)
    top_pairs = []
    for past_context, _ in sorted_past_events:
        past_event = past_context[0]  # Get the first event from the context
        context = tuple(list(past_context) + [target_event])[-forward_model.order:]
        predicted_future_events = forward_model.predict(context, num_events=1)
        if predicted_future_events:
            future_event = predicted_future_events[0]
            top_pairs.append((past_event, future_event))

    print(f"Most probable pairs of past and future events with target event {target_event} in between:")
    for past_event, future_event in top_pairs:
        print(f"Past: {past_event}, Future: {future_event}")

    end_time = time.time()
    total_time = end_time - start_time
    print(f"\nTotal time taken: {total_time} seconds")