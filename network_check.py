import os
import socket
from UtilsCB import clear, print_slow, t

def networking_menu():
    clear()
    print_slow('Start network checker...')
    t()
    clear()
    def show_hostname():
        hostname = socket.gethostname()
        clear()
        t()
        print('Hostname:')
        t(0.02)
        print_slow(hostname)
        print()
        t()
        input('Press Enter to continue...')
        clear()

    def show_ip():
        hostname = socket.gethostname()
        clear()
        ip = socket.gethostbyname(hostname)
        t()
        print('Your IP:')
        t()
        print_slow(ip)
        print()
        t()
        input('Press Enter to continue...')
        clear()

    def ping_checker():
        clear()
        
        print('Ping checker: ')
        try:
            site_name = input('Enter site name: ')
            print()
            os.system(f'ping -n 8 {site_name}')
            print()
            input('Press Enter to continue...')
            clear()

        except Exception as error:
            print(f'Error: {error}')
            t(1)
            clear()

    def dns_lookup():
        clear()
        try:
            dns_site = input('Enter site name: ')
            t()
            dns = socket.gethostbyname(dns_site)
            print('DNS: ')
            t()
            print_slow(dns)
            t()
            input('Press Enter to continue...')
            clear()

        except Exception as error:
            print(f'Error: {error}')
            t(1)
            clear()

    while True:
        print_slow('Network checker', 0.03)
        t()
        print("1 - Show hostname"), t(0.3)
        print("2 - Show IP"), t(0.3)
        print("3 - Ping website"), t(0.3)
        print("4 - DNS lookup"), t(0.3)
        print("0 - Exit"), t(0.3)
        user_choice = input('~> ')
        match user_choice:
            case '1': show_hostname()
            case '2': show_ip()
            case '3': ping_checker()
            case '4': dns_lookup()
            case '0': 
                clear() 
                break
            case _:
                print('Error!')
                t(1)
                clear()