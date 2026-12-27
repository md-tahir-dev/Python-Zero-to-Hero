# Write a Python program to get names of different students from the user and store them in a list. The system should store only those student names that start with the character 'a' and end with the character 'a'.
names=[]
selected=[]
n = int(input("How many names you want to enter: "))
for i in range(n):
    curr_name=input(f"Enter the {i+1} student name: ")
    names.append(curr_name)
for i in names:
    if (i[0]=="a" and i[-1]=="a"):
        selected.append(i)
print(selected)
