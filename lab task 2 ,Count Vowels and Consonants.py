# Program: Count Vowels and Consonants in a Sentence

# taking input from user
sentence = input("Enter a sentence: ")
# initializing counters
vowels = 0
consonants = 0
# converting sentence to lowercase
sentence = sentence.lower()
# using for loop to check each character
for ch in sentence:
    if ch.isalpha():          # check if character is a letter
        if ch in 'aeiou':     # check for vowels
            vowels += 1
        else:                 # remaining letters are consonants
            consonants += 1
# displaying result
print("Number of vowels:", vowels)
print("Number of consonants:", consonants)