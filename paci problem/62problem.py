# Write a Python program to get memory in bytes and convert bytes into gigabytes (GB).
byte=int(input("Enter memory in bytes: "))
gb=float(byte/(1024 ** 3) )
print(f"Memory in GB: {gb:.2f}")