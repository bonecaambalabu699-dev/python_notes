try:
    a = int(input("enter any number :"))
    lst = list(range(1,a))
    print(lst[20])
except ValueError: # for invalid value
    print("you entered invalid value")
except IndexError: # for invalid index number
    print("invalid index")