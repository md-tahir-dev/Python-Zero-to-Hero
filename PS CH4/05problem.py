# Write a program to count the number of zeros in the following tuple:
a = (7, 0, 8, 0, 0, 9)
count_0=a.count(0)
print("Total 0 is ",count_0)
co=0
for x in a:
    if x == 0:
        co+=1
print("Total 0 is ",co)