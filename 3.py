def find_antonym():
    n = int(input("Введите количество пар антонимов: "))

    antonyms = {}
    print("Введите пары антонимов (через пробел):")

    for _ in range(n):
        word1, word2 = input().split()
        #добавление пары для поиска в обе стороны
        antonyms[word1] = word2
        antonyms[word2] = word1

    word = input("Введите слово для поиска антонима: ")

    # Ищем антоним
    if word in antonyms:
        print(f"Антоним: {antonyms[word]}")
    else:
        print(f"Антоним не найден: {word}")


find_antonym()