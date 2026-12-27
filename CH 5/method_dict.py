a = {
    "name":"Muhammad Tahir",
    "Roll no":1122,
    "marks":800,
    "Subject":"ICS"
}
print(a.items())
print(a.keys())
print(a.values())
a.update(City="Lahore")
print(a)
print(a.get("marks"))
a.update({"marks":900})
print(a)