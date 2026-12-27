# Write a Python program to get a scale from the employer and then display the salary according to the employer’s scale using the following criteria:
# If scale is 9, display 10,000
# If scale is 12, display 20,000
# If scale is 15, display 40,000
# If scale is 18, display 50,000
# If scale is 20, display 70,000
scale=int(input("Enter your salary: "))
if(scale==9):
    print("Your salary is 10,000.")
elif(scale==12):
    print("Your salary is 20,000.")
elif(scale==15):
    print("Your salary is 40,000.")
elif(scale==18):
    print("Your salary is 50,000.")
elif(scale==20):
    print("Your salary is 70,000.")
else:
    print("You entered invalid scale.")