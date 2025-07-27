import random

#создаём константы
digits = '0123456789';
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz';
uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
punctuation = '!#$%&*+-=?@^_'
similar = 'il1Lo0O'

chars = ''

#вопросы к пользователю
print('Привет! Запущен генератор паролей. ')
print('Сколько паролей нужно сгенировать? ')
n = int(input())
print('Какой длины должны быть пароли? Рекомендую не менее 10. ')
length_pass = int(input())
print('Добавим цифры? Отправь "+", если "Да" и "-", если "Нет"')
print('Псс.. Пиши "+" - часто это обязательно')
if input() == "+":
    chars += digits
print('Добавим маленькие латинские буквы? Отправь "+", если "Да" и "-", если "Нет"')
print('Псс.. Пиши "+" - не дай мошенникам тебя взломать')
if input() == "+":
    chars += lowercase_letters
print('Добавим БОЛЬШИЕ латинские буквы? Отправь "+", если "Да" и "-", если "Нет"')
print('Псс.. Пиши "+" - это гарантирует лучшую защиту')
if input() == "+":
    chars += uppercase_letters
print('Добавим символы? Отправь "+", если "Да" и "-", если "Нет"')
print('Псс.. Пиши "+" - я люблю символы :)')
if input() == "+":
    chars += punctuation
print('Есть символы, которые можно спутать. Вот они: il1Lo0O. Оставим их? Сейчас они НЕ входят. Отправь "+", если "Да" и "-", если "Нет"')
if input() == "+":
    print('Символы добавлены')
else:
    for i in similar:
        chars = chars[:chars.find(i)]+chars[chars.find(i)+1:]

print(chars)

#генерация пароля
def generate_password(length, chars):
    return random.sample(chars, length)

#нужное количество паролей
for i in range(1, n+1):
    password = generate_password(length_pass, chars)
    print('Пароль №', i, ':', ''.join(password))