import datetime
current_time = datetime.datetime.now()
print(current_time)



import random
random_list = []
random_list = [random.randint(1, 100) for _ in range(101)]
randomer_number = random.choice(random_list)
print(random_list)
print(randomer_number)



import matplotlib.pyplot as plt
number_a = list(range(1, 13))
number_b = random.sample(range(1000), 12)
plt.plot(number_a, number_b)
plt.show()


employees = [
    ["Иванов Иван Иванович", "Менеджер", "22.10.2013", 250000],
    ["Сорокина Екатерина Матвеевна", "Аналитик", "12.03.2020", 75000],
    ["Струков Иван Сергеевич", "Старший программист", "23.04.2012", 150000],
    ["Корнеева Анна Игоревна", "Ведущий программист", "22.02.2015", 120000],
    ["Старчиков Сергей Анатольевич", "Младший программист", "12.11.2021", 50000],
    ["Бутенко Артем Андреевич", "Архитектор", "12.02.2010", 200000],
    ["Савченко Алина Сергеевна", "Старший аналитик", "13.04.2016", 100000]
]



def programmer_bonus(employee):
    if "программист" in employee[1].lower():
        return employee[3] * 0.03
    return 0


def holiday_bonus(employee):
    if employee[0].split()[1].endswith("а"):
        return 2000
    else:
        return 2000



def salary_indexation(employee):
    hire_year = int(employee[2].split(".")[2])
    years = datetime.datetime.now().year - hire_year
    if years > 10:
        return employee[3] * 1.07
    else:
        return employee[3] * 1.05



def vacation_list(employees):
    result = []
    for emp in employees:
        hire_date = datetime.datetime.strptime(emp[2], "%d.%m.%Y")
        if (datetime.datetime.now() - hire_date).days > 180:
            result.append(emp[0])
    return result
print(vacation_list(employees))


admin_number = random.randint(1, 9)
print("Загаданное число:", admin_number)
winners = 0
for number in range(100, 1000):
    digit_sum = sum(map(int, str(number)))
    if digit_sum % admin_number == 0:
        print("Выигрышный номер:", number)
        winners += 1
    if winners == 5:
        break



def coin_toss(n):
    for _ in range(n):
        print(random.choice(["Орел", "Решка"]))
coin_toss(5)


def dice_roll(n):
    for _ in range(n):
        print(random.randint(1, 6))
dice_roll(5)


def generate_password(length):
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    password = ""
    for _ in range(length):
        password += random.choice(chars)
    return password
print(generate_password(10))