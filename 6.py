def find_shortest_way():
    """
    поиск кратчайшего пути перебором всех возможных маршрутов.
    """
    #читаем количество городов и дорог
    cities_count = int(input())
    roads_count = int(input())

    #строим карту дорог
    road_map = {}
    for i in range(roads_count):
        city_1, city_2, length = input().split()
        length = int(length)

        #добавляем дорогу в обе стороны
        if city_1 not in road_map:
            road_map[city_1] = []
        if city_2 not in road_map:
            road_map[city_2] = []

        road_map[city_1].append((city_2, length))
        road_map[city_2].append((city_1, length))

    start_city, finish_city = input().split()

    # Рекурсивная функция для поиска всех путей
    def find_path(current_city, finish, visited_cities, total_distance):
        """
        ищем все возможные пути и возвращаем минимальное расстояние.

        current_city - где мы сейчас
        finish - куда надо прийти
        visited_cities - где уже были
        total_distance - сколько уже прошли
        """
        #ксли дошли до цели, то возвращаем расстояние
        if current_city == finish:
            return total_distance

        #помечаем, что мы здесь были
        visited_cities.add(current_city)

        min_found = 10000000000000

        #идем по всем соседям
        for neighbor, road_length in road_map.get(current_city, []):
            #ксли там еще не были
            if neighbor not in visited_cities:
                #ищем путь от соседа до финиша
                path_length = find_path(neighbor, finish, visited_cities, total_distance + road_length)

                #запоминаем минимальное
                if path_length < min_found:
                    min_found = path_length

        #убираем отметку о посещении возвращаемся назад
        visited_cities.remove(current_city)

        return min_found

    # Запускаем поиск
    shortest = find_path(start_city, finish_city, set(), 0)

    print(shortest)


find_shortest_way()