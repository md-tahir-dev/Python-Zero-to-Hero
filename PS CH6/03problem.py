# Program to detect spam comments

# List of spam keywords
spam_keywords = [
    "Make a lot of money",
    "buy now",
    "subscribe this",
    "click this"
]

# Input comment from user
comment = input("Enter a comment: ")

# Flag to check spam
is_spam = False

# Check if any spam keyword is in the comment
for keyword in spam_keywords:
    if keyword.lower() in comment.lower():
        is_spam = True
        break

# Output result
if is_spam:
    print("This comment is spam.")
else:
    print("This comment is not spam.")
