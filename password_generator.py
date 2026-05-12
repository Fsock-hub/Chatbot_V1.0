import random
from UtilsCB import clear, t, print_slow
def password_generating():
        clear()
        print_slow('Start password generator...')
        t(1)
        clear()

        letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOP"
        digits = "1234567890"
        symbols = "!@#$%&_"
        all_chars = letters + digits + symbols

        def three_password_generate(name):
            try:
                lenght = int(input(f'Выберите длину для {name} (от 6 до 16): '))
                password = ''
                if lenght >= 6 and lenght <= 16:
                
                        for _ in range(lenght):
                            password += random.choice(all_chars)
        
                        print(f"{name}: {password}"), print()
   
                        b = input('Нажмите Enter чтобы продолжить')
                        clear()


                else:
                    print('Длина пароля должна быть от 6 до 16 символов'), print()
                    t(1)
                    clear()
                    

            except Exception as error:
                print(error)
                print()
                t(2)
                clear()
                three_passwords()
                
        def three_passwords():
            three_password_generate('первый пароль')
            
            three_password_generate('второй пароль')
            
            three_password_generate('третий пароль')
            
        def main_menu():
            while True:
                try:
                    print('0 - Выход')
                    print('1 - Сгенерировать пароль')
                    user_input1 = int(input('> '))
                    if user_input1 == 1:
                        password_generating()
                    elif user_input1 == 0:
                        break
                    else:
                        print('Неверный выбор')
                except:
                    print('Ошибка')

        def password_generating():
            try:
                print('0 - назад')
                print('1 - пароль из букв и цифр')
                print('2 - сложный пароль')
                print('3 - сгенертировать 3 пароля сразу')
                user_choise1 = input('> ')
                if user_choise1 == '0':
                    return

                elif user_choise1 == '1':
                    clear()
                    chars = letters + digits

                elif user_choise1 == '2':
                    clear()
                    strong_password()
                    return

                elif user_choise1 == '3':
                    clear()
                    three_passwords()
                    return

                else:
                    print('Неверный выбор'), t()
                    clear()
                    return

            except Exception as error:
                print(error)
                t(1)
                clear()

            try:
                user_choise = int(input('Выберите длину пароля(от 6 до 16): '))
                Password = ''
                if user_choise >= 6 and user_choise <= 16:
                
                        for i in range(user_choise):
                            Password += random.choice(chars)

                        print(f"Ваш пароль: {Password}"), print()
                        input('Нажмите Enter чтобы продолжить')
                        clear()

                else: print('Длина пароля должна быть от 6 до 16 символов'), print()
                t(1)
                clear()

            except:
                print('Нужно ввести число')
                t(1)
                clear()

        def strong_password():
            try:
                choice = int(input('Выберите длину пароля(от 10 до 16): '))
                if choice >= 10 and choice <= 16:

                    password = []

                    password.append(random.choice(letters))
                    password.append(random.choice(digits))
                    password.append(random.choice(symbols))

                    for _ in range(choice - 3):
                        password.append(random.choice(all_chars))
                    random.shuffle(password)

                    final_password = "".join(password)
                    print(f'Ваш пароль: {final_password}')
                    input('Нажмите Enter чтобы продолжить')
                    clear()

                else:
                    print('Недопустимая длина')
                    t(1)
                    clear()

            except:
                print('Нужно ввести число')
                t(1)
                clear()

        while True:
            try:
                print('0 - Выход')
                print('1 - Сгенерировать пароль')
                user_input1 = int(input('> '))
                if user_input1 == 1:
                    clear()
                    password_generating()
                elif user_input1 == 0:
                    clear()
                    break
                else:
                    print('Неверный выбор')
                    t(1)
                    clear()

            except Exception as error:
                print(error), t(1)
                clear()
