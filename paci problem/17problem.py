n=6
tup=[]
for i in range(n):
    curr_num=int(input("Enter number for tuple: "))
    tup.append(curr_num) 
print(f"The numbers in tuple is: {tup}")
temp=list(tup)
temp.clear()
tup=tuple(temp)
print(f"After clearing the tuple: {tup}")
