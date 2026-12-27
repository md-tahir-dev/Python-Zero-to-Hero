# Write a Python program to check whether a username is in encrypted form or not.
username=input("Enter a password: ")
if username.isalpha():
    print("Password isn't encrypted.")
else:
    print("Password is encrypted.")