# Write a Python program to make a Decimal to Binary conversion calculator.
# Enter a decimal number: 100
# Binary of 100 is: 1100100
decimal=int(input("Enter a decimal number: "))
clean_binary = bin(decimal)[2:]
print(f"Binary of {decimal} is: {clean_binary}")
