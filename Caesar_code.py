# константы и переменные
upper_en_alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
lower_en_alphabet = 'abcdefghijklmnopqrstuvwxyz'
upper_ru_alphabet = 'АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
lower_ru_alphabet = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'

capacity_ru = 32
capacity_en = 26

direction = ''
language = ''
step = 0


def encryption(text):   # работа с сообщением
    text_rez = ''
    for i in text:
        if not i.isalpha():
            text_rez += i
            continue
        elif i.isupper():
            j = upper_alphabet.find(i)
            k = find_k(j, direction)
            text_rez += upper_alphabet[k]
        else:
            j = lower_alphabet.find(i)
            k = find_k(j, direction)
            text_rez += lower_alphabet[k]
    return text_rez


def find_k(income, direction):     # поиск индекса нужного символа
    if direction == '+':
        return (income + step) % capacity
    else:
        return (income - step) % capacity


# запрос у пользователя

print('Привет! Я могу зашифровать и дешифровать сообщение с помощью шифра Цезаря')
print('Ты хочешь зашифровать или дешифровать сообщение? Напиши  "+" - если зашифровать, и "-" - если дешифровать')
direction = input()
print('На каком языке будет сообщение? Напиши  1 - если русский, и 2 - если английский')
language = input()
print('Укажи шаг для шифра. Если ты не знаешь шаг, напиши "0"')
step = int(input())
print('Отлично! Настройка завершена. Введи сообщение')
message = input()

# определяем глобальные константы для функций

if language == '1':
    upper_alphabet = upper_ru_alphabet
    lower_alphabet = lower_ru_alphabet
    capacity = capacity_ru
else:
    upper_alphabet = upper_en_alphabet
    lower_alphabet = lower_en_alphabet
    capacity = capacity_en

# обращаемся к функции
if step !=0:
    print(encryption(message))
else:
    for i in range(0, 26):
        step = i
        print(encryption(message))
