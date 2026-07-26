import random
from questions.repo import QuestionRepo

class Question:
    def __init__(self):
        self.repoobject=QuestionRepo()

    def random_number(self):
        return random.sample(range(1, 201), 10)

    def get_questions(self):
        data=self.repoobject.get()
        random_numbers=self.random_number()
        questions=[]
        i=0
        for number in random_numbers:
            for item in data:
                if item["id"]==number:
                    questions.append({
                        "question":item["question"],
                        "options":item["options"],
                        "correct_answer":item["correct_answer"]
                    })
                    i+=1
        return questions
    