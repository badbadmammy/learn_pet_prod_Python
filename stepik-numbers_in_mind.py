import random

print('Добро пожаловать в числовую угадайку')
print('Я могу загадать число до 100. Задай, пожалуйста, первое число, от которого я буду загадывать:')
n = int(input())

#загадываем число
random_num = random.randint(n, 100)

#проверяем введённые данные
def is_valid(text):
    for i in text:
        if i in '1234567890':
            return True
        else:
            return False

count = 0
#игра
while True:
    print('Попытка угадать. Введите число:')
    num = input()
    count +=1
    correct = is_valid(num)
    if correct is False:
        print('А может быть все-таки введем целое число от 1 до 100?')
    else:
        num = int(num)
        if num == random_num:
            print('Вы угадали, поздравляем!')
            print('Сделано ', count, ' попыток.')
            print('Спасибо, что играли в числовую угадайку. Еще увидимся...')
            break
        elif num < random_num:
            print('Ваше число меньше загаданного, попробуйте еще разок')
        else:
            print('Ваше число больше загаданного, попробуйте еще разок')
