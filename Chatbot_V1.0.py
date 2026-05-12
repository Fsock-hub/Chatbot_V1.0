import random
from UtilsCB import print_slow, t, beep, clear
from CalculatorCB import calculator
from TimerCB import time
from tasks import tasks_menu
from password_generator import password_generating
from network_check import networking_menu
from other import other_menu

#lists:
greeting = ['Hello im chat-bot V1.0! How i can help you?', 'Hello friend! How can i help you?', 'Hello user, what are you need today?']

#---------------------------main-menu-----------------------------------------------

print('--------------\nChat-bot V1.0\n--------------'), beep(), t()
print_slow(random.choice(greeting), 0.03), t()
print_slow('I have Calculator, Timer, To-Do tasks, Password generator, Network checker and some fun stuff.', 0.03), t(1)

while True:

    print()
    print_slow(' -Main menu-', 0.03)
    print('| 1 - Calculator'),t()
    print('| 2 - Timer'),t()
    print('| 3 - To-do tasks'),t()
    print('| 4 - Password generator'),t()
    print('| 5 - Network checker'),t()
    print('| 6 - Other'),t()
    print('| 0 - Exit'),t()
    print()
    

    print_slow(' Which is one do you need?')

    try:
        choice = int(input(' ~> '))
        match choice:

            case 1: calculator()

            case 2: time()

            case 3: tasks_menu()

            case 4: password_generating()

            case 5: networking_menu()

            case 6: other_menu()

            case 0:
                clear()
                print_slow(' Are you sure? [Y/N]')
                uchoice = input(' ~> ')
                if uchoice == 'Y' or uchoice == 'y':
                    break
                else:
                    print_slow(' Back to menu...')
                    clear()
                    continue

    except Exception as e:
        print('Error',e)
        t(2)
        clear()

if __name__ == "__main__":
    print()