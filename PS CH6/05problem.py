# Write a program which finds out whether a given name is present in a list or not.
name_list=["Johnson", "Aniston", "Cooper", "Gupta", "Blair", "Clark", "Kennedy", "Bronson", "Sunny", "Smith"]
name=input("Enter name: ")
if name in name_list:
    print("name is present in a list")
else:
    print("name isn't present in a list")