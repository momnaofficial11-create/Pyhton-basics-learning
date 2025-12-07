# Paragraph Word Count

text = input("Enter paragraph: ")

words = text.lower().split()
count = len(words)

freq = {}
for w in words:
    if w in freq:
        freq[w] += 1
    else:
        freq[w] = 1

print("Total words:", count)
print("Word frequency:")
for k, v in freq.items():
    print(k, ":", v)