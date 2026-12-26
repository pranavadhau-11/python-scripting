# os module is built in module used to interact with the operating system. It provides functions to perform various OS-related tasks like file and directory management, process management, and environment variable handling.
#perform various OS-related tasks like file and directory management, process management, and environment variable handling.

import os 
print(os.getcwd()) # prints the current working directory
print(os.listdir()) # prints the list of files and directories in the current working directory
print(os.mkdir("new_directory")) # creates a new directory named "new_directory"
print(os.makedirs("cloud/aws/ec2"))#create multiple directory together
os.remove("file.txt") # removes the file named "file.txt"
os.removedirs("cloud/aws/ec2") # removes the directory named "cloud/aws/ec2" and its parent directories if they are empty
os.rmdir("new_directory") # removes the directory named "new_directory"
os.rename("old_file.txt", "new_file.txt") # renames the file named "old_file.txt" to "new_file.txt"
print(os.path.exists("file.txt")) # checks if the file named "file.txt" exists
print(os.path.isfile("file.txt")) # checks if the path is a file
print(os.path.isdir("new_directory")) # checks if the path is a directory