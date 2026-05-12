import time
from UtilsCB import clear, print_slow, t

def tasks_menu():
        clear()
        print_slow('Starting To-Do Tasks...')
        t()
        clear()

        tasks = []

        def new_task():
            task = input('Введите новое задание: ')
            tasks.append([task, False])

            print_slow('Задания: ')
            t(0.3)

            for i, task in enumerate(tasks, 1):
                status = ': Выполнено' if task[1] else ': Не выполнено'
                print(i, "-", task[0], status)
                t(0.3)
            print()

        def delete_task():

            if len(tasks) <= 0:
                print_slow('У вас нету заданий')

            else:
                print_slow('Задания: ')
                t(0.3)
                for i, task in enumerate(tasks, 1):
                    status = ': Выполнено' if task[1] else ': Не выполнено'
                    print(i, "-", task[0], status)
                    t(0.3)
            print()

            try:
                deleting_task = int(input('Введите номер пункта, который хотите удалить: '))
                print()
                print_slow('Пункт был удален'), print()
                t()
                tasks.pop(deleting_task - 1)

                if len(tasks) <= 0:
                    print()
                    print_slow('Задания: ')
                    print_slow('У вас нету заданий')
                    

                else:
                    print_slow('Задания: ')
                    time.sleep(0.3)
                    for i, task in enumerate(tasks, 1):
                        status = ': Выполнено' if task[1] else ': Не выполнено'
                        print(i, "-", task[0], status)
                        time.sleep(0.3)
                    print()

            except Exception as error:
                print('Error', error)

        def show_tasks():

            if len(tasks) == 0:
                print()
                print_slow('Список пуст')
                
            else:
                print_slow('Задания: ')
                time.sleep(0.3)

                for i, task in enumerate(tasks, 1):
                    status = ': Выполнено' if task[1] else ': Не выполнено'
                    print(i, "-", task[0], status)
                    time.sleep(0.3)
            print()

        def complete_task():
            if len(tasks) == 0:
                print_slow('Список пуст')
                return

            for i, task in enumerate(tasks, 1):
                status = ': Выполнено' if task[1] else ': Не выполнено'
                print(i, "-", task[0], status)
                time.sleep(0.3)
            print()
            try:
                num = int(input('Введите номер выполненого задания: '))
                tasks[num - 1][1] = True

                for i, task in enumerate(tasks, 1):
                    status = ': Выполнено' if task[1] else ': Не выполнено'
                print(i, "-", task[0], status)
                time.sleep(0.3)
                print()

            except Exception as error:
                print('Error', error)
            
                
        def clr_tasks():
            uchoice = input('Вы действительно хотите очистить список? Введите "Y" если хотите очистить его: ')

            if uchoice == 'Y' or uchoice == 'y':
                tasks.clear()
                print_slow('Список был успешно очищен!')
                print()

            else:
                print_slow('Возвращаю в меню...')
                print()

        while True:
            print('1 - Показать список'), t(0.3)
            print('2 - Добавить в список'), t(0.3)
            print('3 - Удалить по индексу'), t(0.3)
            print('4 - Очистить список'), t(0.3)
            print('5 - Отметить выполненый пункт'), t(0.3)
            print('0 - Выход'), t(0.3)

            choice = input('> ')

            if choice == '1':
                clear()
                t()
                show_tasks()
                input('Нажмите Enter чтобы продолжить...')
                clear()
                
            elif choice == '2':
                clear()
                t()
                new_task()
                input('Нажмите Enter чтобы продолжить...')
                clear()

            elif choice == '3':
                clear()
                t()
                delete_task()
                input('Нажмите Enter чтобы продолжить...')
                clear()

            elif choice == '4':
                clear()
                t()
                clr_tasks()
                input('Нажмите Enter чтобы продолжить...')
                clear()

            elif choice == '5':
                clear()
                t()
                complete_task(), print()
                input('Нажмите Enter чтобы продолжить...')
                clear()

            elif choice == '0':
                clear()
                break