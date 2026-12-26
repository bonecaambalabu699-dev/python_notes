import os
os.system("cls")
class file_handeling:
    def __init__(self,mode,file_path,content="\n"):
        self.mode = mode
        self.file_path = file_path
        self.content = content
        self.opration()
    def opration(self):
        with open(self.file_path,self.mode) as f:
            global dict_modes
            dict_modes = {
            "r":read_condn,
            "w":[f.write],
            "a":[f.write],
            "r+":[f.read,f.write],
            "w+":[f.write,f.read],
            "a+":[f.write,f.read]   
        }
        self.read_condn()
    def read_condn():
        usr_inp = int(input(" 1 to read, 0 for readline:- "))
        return f.read if usr_inp == 1 else f.readline

    result = dict_modes[self.mode]()
    if self.mode not in dict_modes:
        print('invalid input')
    elif self.mode == 'r':
        f.seek(0)
        print(result())
    else:
        f.seek(0)
        print(result(self.content))

mode = input("enter your file mode:- ").lower()
if mode not in dict_modes:
    print("INVALID MODE")
elif mode == 'r':
    file_path = input("enter your file path:-  ").lower()
    obj1 = file_handeling(mode,file_path,content)
else:
    file_path = input("enter your file path:-  ").lower()
    content = input('enter your content:- ')
    obj1 = file_handeling(mode,file_path,content)


