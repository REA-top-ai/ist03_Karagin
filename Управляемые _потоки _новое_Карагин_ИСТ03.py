print((6 * 6) - 1 == 8 + 1)
print((3 * 2) - 1 != 13 - 7)
print(3 * (2 - 1) == 4 - 1)


print((6 * 6) - 1 >= 8 + 1)
print((3 * 2) - 1 >= 13 - 7)
print(3 * (2 - 1) > 4 - 1)

#bool_variable = true
#print(bool_variable)
#ошибка заключается в том, что true с маленькой буквы это не булевое зачение

bool_variable = 'true'
type(bool_variable)


bool_variable2 = True
type(bool_variable2)


user_name = input()
Dmitry_check = 'Дмитрий, твое рабочее место...'
hi = 'Добро пожаловать,'
if user_name == 'Дмитрий':
    print(Dmitry_check)
else:
    print(hi + user_name)
