import random 
print(random.random()) # generates a random float between 0.0 to 1.0
print(random.randint(1, 100)) # generates a random integer between 1 and 100

students=["pranav","rahul","sachin","rohit"]
print(random.choice(students)) # randomly selects a student from the list

numbers=[1,2,3,4,5,6,7,8,9]
print(random.choices(numbers,k=3)) # randomly selects 3 numbers from the list

random.shuffle(numbers) # shuffles the list of numbers
print(numbers) # prints the shuffled list of numbers