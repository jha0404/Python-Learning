import json
from pathlib import Path

class QuestionRepo:
    def __init__(self):
        self.path = Path(__file__).resolve().parent / "cricket_quiz.json"

    def get(self):
        with open(self.path, "r", encoding="utf-8") as f:
            data=json.load(f)
        return data