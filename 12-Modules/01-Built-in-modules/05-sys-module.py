#The puthon sys module is built-in module that provide access to python interpreter information and system specific parammeters 
# work with python runtime settings , command line arguments , prigram exectution and interpreter information 


import sys 

# Display the version of Python interpreter
print("Python version")
print(sys.version)

#Display the platform on which the python interpreter is running
print(sys.platform)

#command line arguments passed to the script
print("Command line arguments:")
print(sys.argv)

#exit program 
print("program started")
sys.exit()
print("program ended") # this line will not be executed because sys.exit() terminates the program

#module search path
print("Module search path:")
print(sys.path) # prints the list of directories where Python looks for modules

#object memory size, returns the size of an object in bytes
name = "pranav"
print("Memory size of 'name' object:", sys.getsizeof(name))


#python executable path, returns the path of the Python interpreter executable
print("Python executable path:", sys.executable)


#standard input
name=sys.stdin.readline()
print("Hello",name)

#standard output
print("This is standard output")
sys.stdout.write("Hello Pranav\n")

#standard error , used to display error messages or warnings
sys.stderr.write("This is standard error\n")