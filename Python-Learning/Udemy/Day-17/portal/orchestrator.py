from questions.question import Question
from users.validation import Validation

class Orchestrator:
    def __init__(self):
        self.question = Question()
        self.user = Validation()

    def login(self,Id,Password):
        return self.user.validate(Id,Password)

    def register(self,Name,Id,Age,Password):
        return self.user.register(Name,Id,Age,Password)

    def get_questions(self):
        return self.question.get_questions()

    def start_quiz(self):
        while True:
            id=0
            print("Welcome to the quiz!")
            print("--------------------------------")
            print("Please 1 for login and 2 for register")
            print("--------------------------------")
            choice = input("Enter your choice: ")
            if choice == "1":
                Id = input("Enter your Id: ")
                Password = input("Enter your Password: ")
                if self.login(Id,Password):
                    print("Login successful!")
                    print("--------------------------------")
                else:
                    print("Login failed!")
                    print("--------------------------------")
                    return
            elif choice == "2":
                Name = input("Enter your Name: ")
                Id=str(id+1)
                Age = input("Enter your Age: ")
                Password = input("Enter your Password: ")
                if self.register(Name,Id,Age,Password):
                    print("Registration successful!")
                    print("--------------------------------")
                else:
                    print("Registration failed!")
                    print("--------------------------------")
                    return
            else:
                print("Invalid choice!")
                print("--------------------------------")
                return
            questions = self.get_questions()
            score=0
            for question in questions:
                print(question["question"])
                print(question["options"])
                print("**************************************************")
                answer = input("Enter your answer: ")
                if answer == question["correct_answer"]:
                    score += 1
                print("Correct answer is: ",question["correct_answer"])
                print("**************************************************")
            print("Your score is: ",score)
            print("--------------------------------")
            print("Do you want to play again? (y/n)")
            choice = input("Enter your choice: ")
            if choice == "y":
                continue
            else:
                return