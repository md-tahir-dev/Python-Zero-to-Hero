# Write a Python program to find the number of hours between two dates.
# Get first date
y1 = int(input("Enter year of first date: "))
m1 = int(input("Enter month of first date: "))
d1 = int(input("Enter day of first date: "))
h1 = int(input("Enter hour of first date: "))
min1 = int(input("Enter minute of first date: "))
s1 = int(input("Enter second of first date: "))

# Get second date
y2 = int(input("Enter year of second date: "))
m2 = int(input("Enter month of second date: "))
d2 = int(input("Enter day of second date: "))
h2 = int(input("Enter hour of second date: "))
min2 = int(input("Enter minute of second date: "))
s2 = int(input("Enter second of second date: "))

# Convert both dates into total seconds (simplified: ignoring leap years/month lengths for now)
total_seconds1 = (d1 * 24 * 3600) + (h1 * 3600) + (min1 * 60) + s1
total_seconds2 = (d2 * 24 * 3600) + (h2 * 3600) + (min2 * 60) + s2

# Difference in hours
diff_seconds = total_seconds2 - total_seconds1
diff_hours = diff_seconds / 3600

print(f"Number of hours between two dates: {diff_hours}")
