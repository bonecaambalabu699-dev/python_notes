# finally keyword runs the whole word
try:
    file = open("data.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found.")
finally:
    print("Closing the file.") # i will always run even after invalid data
    file.close()
