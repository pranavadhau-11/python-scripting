import os 
#current directory
print ("current directory is:",os.getcwd())
#list of files and folder 
print("\nfiles and folders:")
for item in os.listdir():
    print(item)
#check directory 
folder= "cloud"
if os.path.exists(folder):
    print(f"\n{folder} exists")
else:
    print(f"\n{folder} does not exist")
    os.mkdir(folder)
#create project folder 
os.makedirs("cloud/aws/ec2",exist_ok=True)
print("\nDirectory structure created successfully")