import os
if (not os.path.exists("data")): # to make data folder if it isnt exist
    os.mkdir('data') # it will make one data folder

for i in range(1,10):
    os.mkdir(f"data/ folder {i}")#make folder form 1 to 10 ,main folder >data folder >these folders 