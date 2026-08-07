file=open("hello.txt","w")
file.write("Hello World!\n")
file.close()
with open("Hello.txt","a") as file:
    file.write("Python is fun!")
with open("hello.txt","r") as file:
    content=file.read()
    print(content)