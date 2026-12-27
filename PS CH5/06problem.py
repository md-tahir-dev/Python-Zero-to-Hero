# Create an empty dictionary. Allow 4 friends to enter their favorite language as value and use key as their names Assume that the names are unique 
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