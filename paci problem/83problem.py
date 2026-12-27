# Write a Python program to get a sentence from the user and allow the user to remove any character from the string.
sentence=input("Enter the sentence: ")
char=input("Enter the character that you want to remove: ")
sentence=sentence.replace(char,"")
print(f"Your revised sentence: {sentence}")