n = int(input())
dictionary = {}

for _ in range(n):
    ru, en = input().split()
    dictionary[ru] = en

phrase = input().split()
print(' '.join(dictionary.get(word, word) for word in phrase))