try:
    age=int(input("Enter your age:"))
    print("your age is",age)
except ValueError:
    print("Error:enter a valid integer")
    