#create file
with open("demo.txt","w") as file:
    file.write("welcome to python file operation")
print("file created successfully")

#Read file
with open("demo.txt","r") as file:
    content=file.read()
print(content)

#append data 
with open("demo.txt","a") as file:
    file.write("\nLearning python file handling")
print("data appended successfully")

#rename a file
import os
os.rename("demo.txt","demo1.txt")
print("file renamed successfully")      

#delte a file
import os
os.remove("demo1.txt")
print("file deleted successfully")