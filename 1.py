def word_frequency(text):
    #разбитие строки на слова
    words = text.lower().split()

    #счет частоты через словарь
    freq = {}
    for word in words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1

    #сортируем словарь по частоте в убывающем порядке
    sorted_words = sorted(freq.items(), key=lambda item: item[1], reverse=True)

    for word, count in sorted_words:
        print(f"{word}")


text = "кот пёс кот кот пёс хомяк попугай кот пёс хомяк кот"
word_frequency(text)