import os
os.system("cls")
def ToBin():
    dec_value = ToDec()
    bin_value = []
    while dec_value > 0:
        bin_value.append(dec_value % 2)
        dec_value = dec_value // 2
    return "".join(map(str,bin_value[::-1]))
def ToOct():
    dec_value = ToDec()
    oct_value = []
    while dec_value > 0:
        oct_value.append(dec_value % 8)
        dec_value = dec_value // 8
    return "".join(map(str,oct_value[::-1]))
def ToDec(n=0):
    if not num_lst:
        return 0
    else:
        last_digit = num_lst.pop()
        return last_digit * (system ** n) + ToDec(n+1)
def ToHexa():
    dec_value = ToDec()
    hexa_value = []
    hexa_value = hexa_value.replace(10,"A").replace(11,"B").replace(12,"C").replace(13,"D").replace(14,"E").replace(15,"F")
    while dec_value > 0:
        hexa_value.append(dec_value % 16)
        dec_value = dec_value // 16
    return "".join(map(str,hexa_value[::-1]))
def validation():
    global num_lst,lst,num,system
    lst = input("from which positive number system to which number system u want to convert:- ").lower().split()
    system = {
            "binary": 2, "octal" : 8, "decimal" : 10, "hexadecimal" : 16
        }
    if lst[0] in system:
        system = system[lst[0]]
    num = input(f"enter your '{lst[0].upper()}' number:- ").upper()
    num_lst = []
    if lst[0] and lst[-1] not in {"binary": 2, "octal" : 8, "decimal" : 10, "hexadecimal" : 16}:
        print('INVALID INPUT')
def choice():
    validation()
    for i in num:
        hex_values = {
            "A": 10, "B": 11, "C": 12,
            "D": 13, "E": 14, "F": 15
        }
        if i in hex_values:
            num_lst.append(hex_values[i])
        else:
            num_lst.append(int(i))
    else:
        conversions = {
        "binary": ToBin,
        "octal": ToOct,
        "decimal": ToDec,
        "hexadecimal": ToHexa
    }
    print(f"your required '{lst[-1].upper()}' is:- {conversions[lst[-1]]()}")
choice()