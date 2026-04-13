text = input("enter a sentence:")
words = text.split()
longest = ""
for word in words:
    if len(word)>len(longest):
        longest = word
print("The Longest word is:", longest)