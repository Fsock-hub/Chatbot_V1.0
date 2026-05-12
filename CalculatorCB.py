from UtilsCB import t, clear, print_slow

def calculator():
    clear()
    print_slow('Calculator started...')
    t()
    clear()
    while True:
        try:
            print('0 - Exit'),t()
            print('1 - Continue'),t()
            usinpt = input('> ')
            clear()
            if usinpt == '0':
                t()
                print('Back to menu...'), t()
                clear()
                break
            elif usinpt == '1':
                a = int(input('Enter first number: '))
                b = int(input('Enter second number: '))
                c = (input('Choose operation (+, -, *, /, **): '))
                clear()
    
                match c:
                    case '+':
                        print('Result: ', a + b)
                        t()
                    case '-':
                        print('Result: ', a - b)
                        t()
                    case '*':
                        print('Result: ', a * b)
                        t()
                    case '/':
                        if b == 0:
                            print('Error! Division by zero! ')
                            clear()
                        else:
                            print('Result: ', a / b)
                            t()
                    case '**':
                        print('Result: ', a ** b)
                        t()
                    case _:
                        t()
                        print('Error! Unknown operation!')
                        t()
                        clear()
            else:
                print('Error!')
                t(1)
                clear()
                
        except Exception as e:
            print('Error! ',e)
            t(1)
            clear()
