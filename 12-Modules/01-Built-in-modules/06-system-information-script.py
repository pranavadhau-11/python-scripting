import sys 

print("===PYTHON SYSTEM INFORMATION====")

#PYTHON VERSION
print("Python version:", sys.version)

#operating system 
print("Operating system:", sys.platform)

#print executable path
print("Python executable path:", sys.executable)

#memory information
print("Memory information:")
name = "pranav"
print("Memory size of 'name' object:", sys.getsizeof(name))

#Command line arguments
print("Command line arguments:")
print(sys.argv)

print("===END OF SYSTEM INFORMATION====")