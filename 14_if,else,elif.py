'''
CONDITIONAL OPERATOR:- it sets condition according to which program reacts

operator
greater than/ less that :- <
greater than equals to/ less than equals to :- <=
equals to :- ==
not equals to :- !=
'''
a = int(input("enter yout value:  "))
if a < 18:
    print("you are under age")
elif a > 110:
    print("you reached our age critarea")
else:
    print("you are selected")

# use if when u have to set single condition
# if u have to set multiple condition use elif but 1st condition always will be if then elif
# else will only execuite if both if and elif is false