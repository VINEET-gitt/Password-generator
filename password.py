import random 
import string
import os
    
def main_logic(length = 12):
    raw_password = [random.choice(string.ascii_lowercase),random.choice(string.ascii_uppercase),random.choice(string.digits),random.choice(string.punctuation)]

    characters = string.ascii_letters + string.digits + string.punctuation
    raw_password += [random.choice(characters) for _ in range(length - 4)]

    random.shuffle(raw_password)
    password = ''.join(raw_password)
    return password

def save_password(platform,email,password):
    with open('Passwords folder/Passwords.txt', 'a', encoding='utf-8') as file:
        file.write(f'{platform} --> {email} : {password}\n')

def password_generator():

    platform = input('For what platform you want the password: ')
    email = input('\nWhich E-mail are you using: ')

    while True:
        p = main_logic(length = 12)
        print(f'\nSuggested password: {p}.')
        choice = input('\nAre you satisfied with the suggested password? (y/n): ').lower()

        if choice.startswith('y'):
            save_password(platform,email,p)
            print('\nSuccesfully saved the password ✅!')
            break
        elif choice.startswith('n'):
            continue
        else:
            print('You entered wrong input, enter \'y\' or \'n\'.')
            continue

try:
    os.mkdir('Passwords folder')
except FileExistsError:
    pass

password_generator()