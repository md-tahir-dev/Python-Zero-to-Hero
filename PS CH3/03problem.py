#  Write a program to detect double space in a string.
line = "This is  name"
if (line.find("  ")) != -1:
    print("there is double space in line")
else:
    print("There is not double space in line")