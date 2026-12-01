#positional argument

def student(name,age):
    print(name,age)
student("pranav",22)

# keyword argument
def student(name,age):
    print(name,age)
student(age=22,name="pranav")

#default argument
def greet(name="user"):
    print("hello,name")
greet()

greet("pranav")
