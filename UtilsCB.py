import os
import time

def clear():
    os.system('cls')

def t(wait = 0.5):
    time.sleep(wait)

def beep():
    (os.system('powershell -Command "[System.Console]::Beep()"'))

def print_slow(text, speed=0.05):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(speed)
    print()
    