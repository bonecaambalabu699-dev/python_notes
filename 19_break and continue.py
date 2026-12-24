 # 
 # break statement :- it stops the loop when it meets the condition
for i in range(1,11,1):
    if(i==6):
        print("loop is going to be stop in i == 6")
        break

# continue statement :- it will skip the given iteration as per condition
for m in range(1,11,1):
    if(m==6):
        print("we are going to skip the iteration when i == 6")
        continue
    print(m)

# pass :- if u r not sure for now but in future u want to update the statement, it wont show any error
for n in range(1,11,1):
    if(n==6):
        print("we are not sure which statemet we have to use here for now")
        pass
    print(n)