import random

class Question:
    def __init__(self, questionText, answers, correctAnswer):
        self.questionText = questionText
        self.answers = answers
        self.correctAnswer = correctAnswer
        
correctAnswers = 0

questions = [
    Question("Mars' moons are named Phobos and _", random.sample(["Demios", "Io", "Titan"], k = 3), "Demios"),
    Question("How far away is the sun at apogee in light seconds?", random.sample(["328 sec", "490 sec", "507 sec"], k = 3), "507 sec"),
    Question("Which is the hottest planet?", random.sample(["Mercury", "Venus", "Earth"], k = 3), "Venus"),
    Question("What is the most abundant gas in Earth's atmosphere?", random.sample(["Nitrogen", "Oxygen", "Carbon Dioxide"], k = 3), "Nitrogen"),
    Question("Which planet has the shortest day?", random.sample(["Mars", "Jupiter", "Saturn"], k = 3), "Jupiter")
    
]

def askQuestion(question):
    global correctAnswers
    
    print(question.questionText)
    
    answerHeaders = ["a", "b", "c"]
    
    for option in question.answers:
        optionIndex = question.answers.index(option)
        
        print(f"""({answerHeaders[optionIndex]}) {option}""")
        
    userAnswer = input("Answer: ").lower()
    
    try:
        userAnswer = answerHeaders.index(userAnswer) 
        if question.answers[userAnswer] == question.correctAnswer:
            print("Correct!\n")
        
            correctAnswers += 1

        else:
            print(f"""Incorrect, the correct answer is: {question.correctAnswer}\n""")

    except:
        print("Invalid input, please enter \"a\" or \"b\" or \"c\"\n")
        askQuestion(question)

print("Outer Space - Multiple Choice Quiz Game\n")

for question in questions:
    askQuestion(question)

print("Quiz Complete!")
print(f"""You answered {correctAnswers} of {len(questions)} questions correctly.""")

if correctAnswers == len(questions): print("Congratulations!")