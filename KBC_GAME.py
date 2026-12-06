"KAUN BANEGA CROREPATI"
questions = ["1.Which is the smallest country in the world by land area?",
             "2.Which planet in our solar system is known as the \"Red Planet\"?",
             "3.In which year did India officially become a Republic?",
             "4.Who wrote the famous play Romeo and Juliet?",
             "5.What is the hardest natural substance found on Earth?"]
answer1 = ["a]monaco","b]Vatican City","c]nauru","d]Tuvalu"]
answer2 = ["a]mercury","b]venus","c]mars","d]jupitar"]
answer3 = ["a]1947","b]1948","c]1949","d]1950"]
answer4 = ["a]William Shakespeare","b]Anton Pavlovich","c]Edgar Allan Poe","d]George Saunders"]
answer5 = ["a]mercury","b]lithium","c]diamond","d]copper"]
answer = [answer1,answer2,answer3,answer4,answer5]




answerq = ["a]monaco","b]Vatican City","c]nauru","d]Tuvalu",2]
answerw = ["a]mercury","b]venus","c]mars","d]jupitar",3]
answere = ["a]1947","b]1948","c]1949","d]1950",4]
answerr = ["a]William Shakespeare","b]Anton Pavlovich","c]Edgar Allan Poe","d]George Saunders",1]
answert = ["a]mercury","b]lithium","c]diamond","d]copper",3]
answey = [answerq[4],answerw[4],answere[4],answerr[4],answert[4]]


level = [500,1000,2000,4000,8000]
print("WELCOME TO THE KBC SHOW")
print("RULES:","\nPRICE FOR EACH CORRECT ANSWER WIN 2X MONEY","\nIF QUESTION OF ANSWER WILL WRONG THEN GAME WILL END")
print("First question start for 500₹\n Any wrong answer of the question will lose the game. SKIP OPTION IS ALSO AVAILABLE")
a=input("start the game(yes or no)")
if a=="yes":
    print("best of luck for the game")
else:
    print("try next time")
for i in range(0,len(questions)):
    question = questions[i]
    print(f"{question} for Rs:{level[i]}")
    print(f"{answer[i]}")
    try:
        reply = int(input("ENTER YOUR ANSWER(1-4) or skip"))
    except ValueError:
        print("thats not a valid number!")
    
    if reply==answey[i]:
            print(f"correct answer, you have won Rs{level[i]}")
    elif reply=="skip":
         break
    else:
            print("wrong answer")
            break
print(f"YOU TAKE THE MONEY TO HOME IS Rs{level[i-1]}")
           



