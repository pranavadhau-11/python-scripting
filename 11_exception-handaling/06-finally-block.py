try:
    num=int(input("Enter a number:"))
    result=100/num
    print ("result:",result)
except ZeroDivisionError:
    print ("cannot divided by zero")
except ValueError:
    print("Invalid input")
finally:
    print ("program execution completed")


    