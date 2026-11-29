#taking a salary data from the user
basic_salary=int(input("enter the basic salary:"))
HRA=input("enter the HRA(20% of salary):")
DA=input("enter the DA:")
Bonus=int(input("enter the bounus:"))

#formula
total=basic_salary+HRA+DA+Bonus

#printing the code result
print(total)