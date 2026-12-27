# Write a program to input eight numbers from the user and display all the unique numbers (once).
# Program to input 8 numbers and display unique ones

# Take input from user
nums = input("Enter 8 numbers separated by space: ").split()[:8]

# Convert to set to remove duplicates
unique_nums = set(nums)

# Display result
print("Unique numbers are:", unique_nums)
