#reading
with open("C:/Users/gkira/OneDrive/Desktop/.py/basic_fo.py","r") as f:
    content=f.read()
    print(content)

#writing
with open("data.txt","w") as f:
    f.write("Hello,world!\n")

#appending
with open("data.txt","a") as f:
    f.write("New line added.\n")

#line by line
with open("data.txt","r") as f:
    for line in f:
        print(line.strip())