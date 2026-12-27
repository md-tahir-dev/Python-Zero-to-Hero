# . Write a python program using function to convert Celsius to Fahrenheit.
def CeltoFah(cel):
    return (cel * 9/5) + 32
cel=float(input("Enter the Celsius: "))
fah=CeltoFah(cel)
print(f"The Fahrenheit for the {cel} Celsius is {fah} Fahrenheit")