line = input()
words = line.split()

freq = {}

for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

sorted_words = sorted(freq.items(), key=lambda x: -x[1])

for word, _ in sorted_words:
    print(word)