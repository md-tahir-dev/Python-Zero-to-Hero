# Write a program to create a dictionary of Hindi words with values as their English translation. Provide user with an option to look it up!

word={"a jao":"come",
    "khana":"food",
     "sona":"sleep" }
print("Here key of urdu words: ",word.keys())
key=input(str("Enter a word: "))
print("Here is it's translation: ",word.get(key))