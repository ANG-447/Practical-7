import os

filename = "myfile.txt"

with open(filename, "w")as f:
    f.write("Hello, this is the first line")

with open(filename, "a")as f:
    f.write("\nThis is second line")

with open(filename, "r")as f:
    print("File Contents:")
    print(f.read())

print("File saved at",os.path.abspath(filename))
    