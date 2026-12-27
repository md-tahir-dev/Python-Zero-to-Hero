id=[]
while(True):
    curr_id=int(input("Enter your id: "))
    if curr_id in id:
        print("You entered a dulicate id.")
        break
    id.append(curr_id)
print(id)