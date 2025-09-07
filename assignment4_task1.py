with open("file.txt", "r") as f:
    read = f.readline()
    print("Line 1 : ", read)
    read = f.readline()
    print("Line 2 : ", read)

try:
    with open("myfile.txt", "r") as f:
        read = f.read()
        print(read)
except FileNotFoundError:
    print("Error : The file not found!!")