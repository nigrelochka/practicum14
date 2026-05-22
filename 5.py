def count_descendants(tree, name):
    """
    рекурсивная функция для подсчета количества всех потомков.

    аргументы:
        tree (dict): словарь {родитель: [список детей]}
        name (str): имя, для которого считаем потомков

    возвращает:
        int: количество всех потомков (дети, внуки, правнуки и т.д.)
    """
    #базовый случай, если у человека нет детей
    if name not in tree:
        return 0

    #счёт детей и рекурсивно их потомков
    count = 0
    for child in tree[name]:
        # 1 за самого ребенка + все его потомки
        count += 1 + count_descendants(tree, child)

    return count


def build_family_tree(n):
    """
    построение генеалогического древа из n отношений.

    аргументы:
        n (int): количество родительских отношений

    возвращает:
        dict: словарь {родитель: [список детей]}
    """
    tree = {}

    for _ in range(n):
        parent, child = input().split()

        #добавление ребенка к списку детей родителя
        if parent not in tree:
            tree[parent] = []
        tree[parent].append(child)

    return tree


def main():
    n = int(input())
    tree = build_family_tree(n)
    person = input()

    #подсчет потомков
    result = count_descendants(tree, person)

    print(result)


main()