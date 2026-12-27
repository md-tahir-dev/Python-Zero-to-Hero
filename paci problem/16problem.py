n=int(input("Enter a number: "))
tup=[]
for i in range(n):
    curr_num=int(input("Enter number for tuple: "))
    tup.append(curr_num)
sum=0
for i in range(n):
    sum+=tup[i] 
print(f"The sum of numbers is {sum}")
