w = input("Enter the text to save in file : ")

with open("output.txt", "w") as f:
    f.write(w)
    print("Data successfully written to the file output.txt")

a = input("Enter the additional text data in file : ")
with open("output.txt", "a") as f:
    f.write(a)
    print("Data successfully appended to the file output.txt")


with open("output.txt", "r") as reading:
    r = reading.read()
    print("Final output of output.txt file : ")
    print(r)