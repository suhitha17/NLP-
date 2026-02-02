spam_words = ["win","money", "cash", "free"]
message = input("Enter the message: ").lower()
found_spam_words = []
for word in spam_words:
    if word in message:
        found_spam_words.append(word)
if len(found_spam_words) > 0:
    print(True)
    print(found_spam_words)
else:
    print(False)
    print(found_spam_words)
