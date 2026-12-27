# We need to decide scholarship eligibility based on marks using a function. The function will check the marks against given conditions and return the scholarship result.
def checkScholarship(marks):
    if(marks>1100):
        print("Scholarship Result: Free Education.")
    elif(marks>1000):
        print("Scholarship Result: 80% monthly fees deduction.") 
    elif(marks>900):
        print("Scholarship Result: 60% monthly fees deduction.") 
    elif(marks>800):
        print("Scholarship Result: 40% monthly fees deduction.") 
    elif(marks>700):
        print("Scholarship Result: 30% monthly fees deduction.")
    elif(marks>600):
        print("Scholarship Result: There Is No Scholarship") 

marks=int(input("Enter your marks: "))
checkScholarship(marks)