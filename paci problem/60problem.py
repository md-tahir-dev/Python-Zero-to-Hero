# Write a Python program to get a bio from the user and count a specific word in that bio.
# Get bio from user
bio = input("Enter your bio: ")
word = input("Enter the word you want to count: ")
count = bio.lower().split().count(word.lower())
print(f"The word '{word}' appears {count} time(s) in your bio.")
