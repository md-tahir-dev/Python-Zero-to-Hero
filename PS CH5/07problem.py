# If the names of 2 friends are same; what will happen to the program in problem 6?
# it will store first, and also consider the first value
fav_lang={} 

name = input("Enter friends name: ")
lang = input("Enter Language name: ")
fav_lang.update({name: lang})
name = input("Enter friends name: ")
lang = input("Enter Language name: ")
fav_lang.update({name: lang})
name = input("Enter friends name: ")
lang = input("Enter Language name: ")
fav_lang.update({name: lang})
name = input("Enter friends name: ")
lang = input("Enter Language name: ")
fav_lang.update({name: lang})


print(fav_lang)