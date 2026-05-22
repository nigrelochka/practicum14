def translate_phrase():
    n = int(input("Введите количество пар слов: "))

    dictionary = {}
    print("Введите пары слов (русское слово - английский перевод):")
    for _ in range(n):
        line = input().strip()
        #разделение по пробелу или дефису
        if ' - ' in line:
            russian, english = line.split(' - ')
        else:
            russian, english = line.split()
        dictionary[russian.lower()] = english

    phrase = input("Введите фразу для перевода: ")

    words = phrase.split()
    translated_words = []

    for word in words:
        #лчистка слова от знаков препинания
        clean_word = word.strip('.,!?;:()[]{}"\'')
        #поиск перевода в словаре, привод к нижнему регистру)
        if clean_word.lower() in dictionary:
            translated_words.append(dictionary[clean_word.lower()])
        else:
            translated_words.append(clean_word)

    result = ' '.join(translated_words)
    print("\nПеревод:")
    print(result)


translate_phrase()