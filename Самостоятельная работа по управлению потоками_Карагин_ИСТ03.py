#задача 1

import random
name = input()
question = 'Я закрою яп на отлично?'
answer = ''
random_number = random.randint(1, 9)
print(random_number)
if random_number == 1:
    answer = 'Да, безусловно'
elif random_number == 2:
    answer = 'Это решительно так'
elif random_number == 3:
    answer = 'Без сомнения'
elif random_number == 4:
    answer = 'Ответ туманный, попробуйте еще раз'
elif random_number == 5:
    answer = 'Спрсите еще раз позже'
elif random_number == 6:
    answer = 'Лучше не говорить вам сейчас'
elif random_number == 7:
    answer = 'Мои источники говорят "нет"'
elif random_number == 8:
    answer = 'Прогноз не очень хороший'
elif random_number == 9:
    answer = 'Очень сомнительно'
print(name + ' спрашивает: ' + question)
print("Магический шар отвечает: " + answer)
pass
#задача 2

