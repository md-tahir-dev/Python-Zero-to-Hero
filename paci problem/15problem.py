# The password must contain at least one number.
# The password must contain at least one alphabetic character.
# The password length must be less than 8 characters.
def ispasswordvaild():
    password=str(input("Enter a password: "))
    lenofpwd=len(password)
    if lenofpwd<8:
        print("password length must be less than 8 characters")
        return
    if not any(char.isdigit() for char  in password):
        print("password must contain at least one number")
        return
    if not any(char.isalpha() for char in password):
        print("Error: The password must contain at least one alphabetic character.")
        return 
    print("Password is acceptable.")
ispasswordvaild()