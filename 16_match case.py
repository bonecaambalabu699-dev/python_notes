# it is similar to if and elif but more easier
x = int(input("write anyone no form 1 to 5:    "))
#x is variable to match
match x:
    case 1:
        print("value of x is one ")
    case 2:
        print("value of x is two")
    case 3:
        print("value of x is three")
    case 4:
        print("value of x is four")
    case 5:
        print("value of x is five")
    case _:
        print(x)
 