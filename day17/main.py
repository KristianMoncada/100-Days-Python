from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []

for i in question_data:
    question = Question(i["text"], i["answer"])
    question_bank.append(question)

quiz = QuizBrain(question_bank)

while quiz.stil_has_questions():
    question = quiz.next_question()