# Write a Python program to display numbers from 1 to 30, showing only the even numbers.
for i in range(1, 30+1):
    if(i%2==0):
        print(f"{i}    ",end="")