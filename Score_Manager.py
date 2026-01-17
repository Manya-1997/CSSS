import json
import os

FILE = "scores.json"

current_user = None
scores = {}
total_score = 0


def load_scores():
    global scores
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            scores = json.load(f)
    else:
        scores = {}


def save_scores():
    global scores
    with open(FILE, "w") as f:
        json.dump(scores, f)
