n = int(input())
antonyms = {}

for _ in range(n):
    a, b = input().split()
    antonyms[a] = b
    antonyms[b] = a

word = input().strip()
print(antonyms.get(word, word))