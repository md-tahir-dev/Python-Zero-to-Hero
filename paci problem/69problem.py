l=[]
for i in range (6):
    curr_id=int(input(f"Enter your identity numbers: "))
    l.append(curr_id)
print(l)
l.clear()
if(len(l)==0):
    print("List is empty")
else:
    print(f"List isn't empty")
    