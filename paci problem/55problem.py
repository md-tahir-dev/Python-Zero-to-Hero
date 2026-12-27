# Write a Python program to get age from the user in years, and convert that age into seconds, minutes, and hours.
# Enter your age in years: 20
# Your age in hours: 175200
# Your age in minutes: 10512000
# Your age in seconds: 630720000
year=int(input("Enter your age in years: "))
hours=year*24*365
minutes=hours*60
seconds=minutes*60
print(f"Your age in hours: {hours}")
print(f"Your age in minutes: {minutes}")
print(f"Your age in seconds: {seconds}")