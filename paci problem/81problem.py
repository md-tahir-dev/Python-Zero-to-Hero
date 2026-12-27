# Write a Python program to get a name from the user, check whether it is in lowercase or not, and if it is not in lowercase, convert it into lowercase.
name=input("Enter your name: ")
if name.islower():
    print(f"Your entered name is in lower case: {name}")
else:
    print(f"Your entered name isn't in lower case: {name}")
    name=name.lower()
    print(f"Your name is in lower case {name}")