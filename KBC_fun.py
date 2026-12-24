def continuee():
    while True:
            z = input("to kya ham khel ko aage bdhai? (yes/no)=    ").strip().lower()
            if z == "yes":
                print("toh chalea fir khel ko aage bdhate hai")
                break
            elif z == "no":
                print("theek hai fir aapse milte hai agle khel me")
                exit() 
            else:
                print("invalid input")
def seahi_jabab():
    print(f"bilkul seahi jabab aapne jeeta {money} rupe")
def galat_jabab():
    print("galat jabab")
    print("aapse milke acha laga")
    print("milte hai fir khabi")
def ans_selection(que,right_q):
    global money
    while True:
        ans = input("enter correct option :- ").title()
        if ans in right_q:
            money += m
            seahi_jabab()
            break
        elif ans in que:
            galat_jabab()
            money -= m1
            exit()
        else:
            print("invalid answer")
def paisa(money):
    print("chalea khoob badhiya khela aapne")
    print(f"aap jeete {money} rupe")
def new_lvl():
        while True:
            z = input("to kya ham khel ko aage bdhai? (quit/proceed)=    ").strip().lower()
            if z == "proceed":
                print("toh chalea fir khel ko aage bdhate hai")
                paisa(money)
                break
            elif z == "quit":
                print("theek hai fir aapse milte hai agle khel me")
                paisa(money)
                exit() 
            else:
                print("invalid input")