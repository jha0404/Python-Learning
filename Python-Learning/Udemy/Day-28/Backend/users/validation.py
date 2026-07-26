from Backend.users.repo import UserRepo
class Validation:
    def __init__(self):
        self.repoobject=UserRepo()

    def validate(self,Id,Password):
        return self.repoobject.get(Id,Password)
    
    def register(self,Name,Id,Age,Password):
        return self.repoobject.put(Name,Id,Age,Password)