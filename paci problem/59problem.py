# Write a Python program to get the first and last name from the user and display the full name with both names capitalized.
# Enter your first name: muhammad
# Enter your last name: ali
# Your full name is: Muhammad Ali

first_name=input("Enter your first name: ")
last_name=input("Enter your last name: ")
cap=first_name.capitalize()+" "+last_name.capitalize()
print(f"Your full name is: {cap}")