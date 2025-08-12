more_10 = [0, 'A', 'B', 'C', 'D', 'E', 'F']

# нужен ли перевод в 10ю систему предварительно
def with_dec(old_not, new_not):
    is_dec = True:
    for i in range (1, 10):
        if new_not == old_not ** i:
            is_dec = False
    return is_dec


# функция перевода из 10й системы
def new_notation_dec(basic_not_dec, numb_def_dec):
    numb_dec = [] 

    #''.join(new_word)


# функция прямого перевода в новую систему
def new_notation(basic_not, numb_def):
    new_num = 0
    for i in range(len(numb_def)):
        part_list = numb_def[-1]
        if part_list.isalpha():
            #if part_list == 'A':
            #    new_num += 10 * basic_not ** i
            #elif part_list == 'F':
            #    new_num += 15 * basic_not ** i
            #else:
            #    new_num = 'ОШИБКА ВО ВВЕДЁННЫХ ДАННЫХ'
            #    break
        else:
            new_num += int(part_list) * basic_not ** i
        del numb_def[-1]
    return new_num


# запрос у пользователя
result = 0
new_10 = 0
print('Привет! Я могу перевести число из одной системы счисления в другую')

basic_notation = int(input('Введи исходную систему счисления для числа: '))
next_notation = int(input('Введи необходимую систему счисления для числа: '))
numb_list = list(input('Всё настроено. Введите число: '))

if with_dec(basic_notation, next_notation):
    new_10 = new_notation_dec(basic_notation, numb_list)
    result = new_notation(basic_notation, new_10)

print('Итоговое число: ', notation_new(basic_notation, numb_list), 'Новая система счисления: ', next_notation)
