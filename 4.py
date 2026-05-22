def find_form():
    n = int(input())

    shapes = {}

    for _ in range(n):
        parts = input().split()
        form = parts[0]
        #добавление всех предметов с этой формой
        for item in parts[1:]:
            shapes[item] = form

    #искомый предмет
    search = input()

    #выводим форму или сам предмет, если не найден
    print(shapes.get(search, search))


find_form()