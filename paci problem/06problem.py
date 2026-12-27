age=int(input("Enter your age: "))
if(age>=18):
    print("You are able to participate in voting")
else:
    print(f"Sorry! You cannot participate in voting, you will be able to participate after {18-age} years")