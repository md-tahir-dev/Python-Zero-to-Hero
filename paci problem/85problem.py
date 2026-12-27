# Write a Python program to get a number from the user. The system should auto-increment the number, and half of the user-entered number should be incremented.
num = int (input("Enter a number: "))
auto_increment=num+1
half_increment=(num/2)+1
print(f"After the auto-increment: {auto_increment}")
print(f"After the half of the user-entered number incremented: {half_increment}")