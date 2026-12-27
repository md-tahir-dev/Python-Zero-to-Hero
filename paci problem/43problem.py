username=input("Enter username: ")
if len(username)>7 and username.isalnum() and any(char.isdigit() for char in username):
    print("Valid username!")
else:
    print("Invalid username! Must be alphanumeric and longer than 8 characters.")