# запрос у пользователя

def notation_new(basic_not, next_not, numb_def):
    new_num = 0
    for i in range(len(numb_def)):
        part_list = numb_def[-1]
        if part_list.isalpha():
            if part_list == 'A':
                new_num += 10 * basic_not ** i
            elif part_list == 'F':
                new_num += 16 * basic_not ** i
            else:
                new_num = 'ОШИБКА ВО ВВЕДЁННЫХ ДАННЫХ'
                break
        else:
            new_num += int(part_list) * basic_not ** i
        del numb_def[-1]
    return new_num


# запрос у пользователя


print('Привет! Я могу перевести число из одной системы счисления в другую')
basic_notation = int(input('Введи исходную систему счисления для числа: '))
next_notation = int(input('Введи необходимую систему счисления для числа: '))
numb_list = list(input('Всё готово! Введите число: '))


print('Итоговое число: ', notation_new(basic_notation, next_notation, numb_list), 'Новая система счисления: ', next_notation)
