x = input('''Вы поедете на бал?
Ответ:''')
if not (x.lower() == 'да') == False or not (x.lower() == 'нет') == False:
    print('Неверно')
else:
    print('Верно')
