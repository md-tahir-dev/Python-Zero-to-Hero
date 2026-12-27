#  Write a python function which converts inches to cms.
def inch_to_cm(n):
    return n*2.54
n=float(input("Enter inches to convert into centimeters: "))
cm=inch_to_cm(n)
print(f"{n} inches is equal to {cm} centimeters")