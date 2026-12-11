try:
    a=int(input("enter first number:"))
    b=int(input("enter second number:"))
    result=a/b
    print("Result:",result)
except ZeroDivisionError:
    print("cannot divide by zero")

except ValueError:
    print("please enter valid number")
except Exception as e:
    print("unexpected error:")
