# You need a program that:

# Reads an existing file.

# Accepts two numbers from the user.

# Adds those two numbers.

# Writes the result back into the same file.
f = open("demofile.txt")
print(f.read())
f.close()
val1=int(input("Enter 1 number: "))
val2=int(input("Enter 2 number: "))
total=val1+val2
total=str(total)
f=open("demofile.txt","a")
f.write(f"\n{total}")
f.close()