# Write a Python program to get the names from a list that end with the letter 'f'.
names = ["Asif", "Ali", "Yousaf", "Ahmed", "Arif"]
for i in names:
    if i[-1]=="f":
        print(i," ",end="")