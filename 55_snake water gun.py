import random 
score1 = 0
score2 = 0
def swg(c,user):
    global score1,  score2
    if (c==0 and user == 0 ) or (c==1 and user == 1 ) or (c==2 and user == 2 ):
        pass
    elif (c==0 and user == 1) or (c==1 and user == 2) or (c==2 and user == 0):
        score2 += 1   
    else:
        score1 += 1 

while (score1 < 3 and score2 < 3):
    user = int(input("0 = snake, 1 = water, 2 = gun:-"))
    c =  random.randint(0,2)
    print(f"computer choosed {c}")
    swg(c,user)

if (score1 == score2):
    print("draw")
elif (score1>score2):
    print("you win")
else:
    print("you loss")