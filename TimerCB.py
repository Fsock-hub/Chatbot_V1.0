import time
import datetime
import os
from UtilsCB import clear, t, beep, print_slow

def time():
    clear()
    print_slow('Time started...')
    t()
    clear()

    def timer():
        try:
            time1 = int(input("How many seconds?: "))
            clear()

            for i in range(time1, 0, -1):
                minutes = i // 60
                seconds = i % 60

                print(f"------\n {minutes}:{seconds}\n------")
                t(1)
                clear()

            
            for _ in range(5):
                print("Time out!"), beep()
                t(0.3)
                clear()
                t(0.3)

        except Exception as error:
            print(error)

    def time_now():
        clear()
        now = datetime.datetime.now()
        if now.minute < 10:
            a = '0'
        else:
            a = ''
        print(f'\n---------\n {now.hour}:{a}{now.minute} \n---------\n')
        input('Press Enter to continue')
        clear()
        
    while True:
        print('0 - Exit')
        print('1 - Timer')
        print('2 - Time now')
        try:
            user_choise = input('> ')

            if user_choise == '0':
                clear()
                break
            elif user_choise == '1':
                clear()
                timer()
            elif user_choise == '2':
                clear()
                time_now()
            else:
                print('Error')

        except Exception as error:
            print(error)
