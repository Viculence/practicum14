n = int(input())
shapes = {}

for _ in range(n):
    parts = input().split()
    shape = parts[0]
    for item in parts[1:]:
        shapes[item] = shape

item = input().strip()
print(shapes.get(item, "Не найдено"))