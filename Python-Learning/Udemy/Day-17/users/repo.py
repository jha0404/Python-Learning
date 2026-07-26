import json
from pathlib import Path

class UserRepo:
    def __init__(self):
        self.path = Path(__file__).resolve().parent / "users.json"

    def put(self,Name,Id,Age,Password):
        with open(self.path, "r", encoding="utf-8") as f:
            data=json.load(f)
        data.append({
                "Name":Name,
                "Id":Id,
                "Age":Age,
                "Password":Password
            })
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    
    def get(self,Id,Password):
        with open(self.path, "r", encoding="utf-8") as f:
            data=json.load(f)
        for user in data:
            if user["Id"] == Id and user["Password"] == Password:
                return True
        return False