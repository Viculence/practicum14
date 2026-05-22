n = int(input())
children = {}

for _ in range(n):
    parent, child = input().split()
    if parent not in children:
        children[parent] = []
    children[parent].append(child)


def count_descendants(person):
    """ Рекурсивная функция, подсчитывающая количество всех
    потомков для заданного человека в генеалогическом дереве.
    :param person: имя человека, у которого подсчитываются потомки.
    :return: общее количество всех потомков.
    """
    if person not in children:     # базовый случай
        return 0

    total = 0

    for kid in children[person]:   # рекурсивный случай
        total += 1 + count_descendants(kid)
    return total


name = input().strip()
print(count_descendants(name))