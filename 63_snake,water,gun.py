import random, os, time
score_pc, score_player = 0, 0
highest = int(input("choose highest score:- "))
def clear():
    time.sleep(3)
    os.system("cls")
def game():
    global score_pc, score_player
    choice = input("choose any one from snake, water and gun:- ").lower()
    choice_pc = random.randint(1, 3)
    if ((choice_pc == 1 and choice == "snake") or (choice_pc == 2 and choice == "water") or (choice_pc == 3 and choice == "gun")):print("draw"),clear()
    elif ((choice_pc == 1 and choice == "water") or (choice_pc == 2 and choice == "gun") or (choice_pc == 3 and choice == "snake")):
        score_pc += 1
        print(f"opponent's score {score_pc}")
        clear()
    elif ((choice_pc == 3 and choice == "water") or (choice_pc == 1 and choice == "gun") or (choice_pc == 2 and choice == "snake")):
        score_player += 1
        print(f"your score {score_player}")
        clear()
    else:print("invalid input")
while score_pc < highest and score_player < highest:
    game()
if score_pc >= highest:
    print(f"OPPONENT WON THE GAME, OPPONENT'S SCORE:- {score_pc}")
elif score_player >= highest:
    print(f"YOU WON THE GAME, YOUR SCORE:- {score_player}")