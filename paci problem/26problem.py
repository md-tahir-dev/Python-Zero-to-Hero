# Write a Python program to get a student’s name from the user. If the student’s name is "xyz", then do not allow him/her to take admission. Otherwise, display a message that admission is allowed.
name =  input("Enter your name: ")
if(name == "xyz"):
    print("You do not allowed to take admission.")
else:
    print("You are allowed to take admission.")