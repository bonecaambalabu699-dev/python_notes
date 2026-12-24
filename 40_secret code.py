code = input("to encode type {encode} or to decode type {decode}:-  ").lower()
random1 = "abc"
random2 = "xyz"
new_word = []
if (code == "encode"):
    input1 = input("enter your message:- ")
    words = input1.split()
    for i in words:
        if (len(i)>=3):
            adding = random1 + i[1:len(i)] + i[0] + random2
            new_word.append(adding)
        elif (len(i)<=2):
            new_word.append(i[::-1])
    print(" ".join(new_word))
elif (code == "decode"):
    input2 = input("enter your encoded code:-   ")
    words1 = input2.split()
    for i in words1:
        i=i.replace(random1,"")
        i=i.replace(random2,"")
        adding1 = i[-1] + i[0:len(i)-1]
        new_word.append(adding1)
    print(" ".join(new_word))
else:
    print("INVALID INPUT, PLEASE TRY AGAIN")
