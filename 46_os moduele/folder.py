import os
folder1 = os.listdir("data") #it will make list of folders present in folder data
print(folder1)
for j in folder1:
    print(j)


for i in folder1:
    print(i)
    print(os.listdir(f"data/{i}")) #it will print folders or file inside subfolders