
# list Practice and Functions

science_list=["physics","chemistry","Biology","math"]
print(science_list[3])
arts_list=["science","general math",["English","Urdu"]]
print(arts_list[2][1])
list3=science_list+arts_list
print(list3)
# --- Append Method Practice ---
# Append ہمیشہ لسٹ کے بالکل آخر میں نیا ڈیٹا جوڑتا ہے

science_list.append("Computer Science")
print("After Append:", science_list)
print("Before Append:",arts_list)
arts_list.append("islamiat Elective")
print("After Append:",arts_list)
# --- Insert Method Practice ---
# Insert لسٹ کے اندر کسی بھی مخصوص پوزیشن پر نیا ڈیٹا داخل کرتا ہے

print("Before Insert:", science_list)

# پوزیشن 1 پر نیا مضمون داخل کرنا
science_list.insert(1, "Tarjma.ul.Quran")
print("After Insert:", science_list)

# output
# math
# Urdu
# ['physics', 'chemistry', 'Biology', 'math', 'science', 'general math', ['English', 'Urdu']]
# After Append: ['physics', 'chemistry', 'Biology', 'math', 'Computer Science']
# Before Append: ['science', 'general math', ['English', 'Urdu']]
# After Append: ['science', 'general math', ['English', 'Urdu'], 'islamiat Elective']
# Before Insert: ['physics', 'chemistry', 'Biology', 'math', 'Computer Science']
# After Insert: ['physics', 'Tarjma.ul.Quran', 'chemistry', 'Biology', 'math', 'Computer Science']