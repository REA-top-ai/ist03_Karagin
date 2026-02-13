favor_word = 'Добро'
print(favor_word)

first_name = input()
last_name = input()
new_account = last_name[0:5]
temp_password = last_name[2:6]
print(new_account, temp_password)


def account_generator(first_name, last_name):
    return first_name[:3] + last_name[:3]

def password_generator(first_name, last_name):
    return first_name[-3:] + last_name[-3:]

company_motto = "Мечты сбываются"
second_to_last = company_motto[-2]
print(second_to_last)
final_word = company_motto[-4:]
print(final_word)

password = "theycallme\"crazy\"91"
print(password)

