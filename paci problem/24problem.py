# Write a Python program to get the name of a week day from the user and display “Holiday” if the input is Sunday or Friday.
day=input("Enter a week day: ")
if day.lower() in["friday","sunday"]:
    print("Holiday")
else:
    print("Not Holiday")