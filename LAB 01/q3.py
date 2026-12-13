sentence = input("Enter a sentence: ")

vowels = 0
consonants = 0

unique_chars = set()
frequency = {}

for ch in sentence:

    if ch != " ":
        unique_chars.add(ch)

    if ch.isalpha():
        if ch.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1

    if ch in frequency:
        frequency[ch] += 1
    else:
        frequency[ch] = 1

print("\nVowels:", vowels)
print("Consonants:", consonants)

print("Unique Characters:", unique_chars)
print("Number of Unique Characters:", len(unique_chars))

print("\nRepeated Characters:")

for ch, count in frequency.items():
    if count > 1:
        print(ch, ":", count)

reverse = ""
i = len(sentence) - 1

while i >= 0:
    reverse += sentence[i]
    i -= 1

print("\nReversed Sentence:", reverse)

print("First Five Characters:", sentence[:5])
print("Last Five Characters:", sentence[-5:])