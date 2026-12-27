# Replace the double space from problem 3 with single spaces
line = "This is  name"
if (line.find("  ")) != -1:
    line=line.replace("  ","   ")
else:
    print("There is not double space in line")
print(line)