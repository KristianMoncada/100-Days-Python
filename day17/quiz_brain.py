class QuizBrain:
    def __init__(self, questions_list):
        self.question_number = 0
        self.questions_list = questions_list
        self.score = 0

    def next_question(self):
        current_question = self.questions_list[self.question_number].text
        user_answer = input(f"Q.{self.question_number}: {current_question} (True or False)?: ")
        self.check_answer(user_answer, self.questions_list[self.question_number].answer)
        self.question_number += 1

    def stil_has_questions(self):
        if self.question_number < len(self.questions_list):
            return True
        else:
            return False

    def check_answer(self, user_answer, current_question):
        if user_answer.lower() == current_question.lower():
            print("You got it right")
            self.score += 1
        else:
            print("You got it wrong")
        print(f"Correct answer is {current_question.answer}")
        print(f"Your current score is {self.score}")