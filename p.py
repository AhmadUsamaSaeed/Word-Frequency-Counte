# # **Word Frequency Counter**

# # Ask user to input a paragraph.
# # Count how many times each word appears and display the top 3 most common words.

# # *(Concepts: Dictionaries, String, Loops)*
paragraph = input("Enter your paragraph: ")

paragraph_store = {}
words = paragraph.split()

for word in words:
    word = word.lower()  # optional: make it case-insensitive
    paragraph_store[word] = paragraph_store.get(word, 0) + 1

print(paragraph_store)

