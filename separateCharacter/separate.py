import threading
import pandas as pd

with open("shivangi.txt", "r") as file:
    data = file.read()
def separate_characters():
    for c in data:
        if c.isalpha():
            with open("characters.txt", "a") as file:
                file.write(c)
def separate_numeric():
    for c in data:
        if c.isdigit():
            with open("numbers.txt", "a") as file:
                file.write(c)
def separate_special():
    for c in data:
        if not c.isalpha() and not c.isdigit():
            with open("special.txt", "a") as file:
                file.write(c)
thread1 = threading.Thread(target=separate_characters)
thread2 = threading.Thread(target=separate_numeric)
thread3 = threading.Thread(target=separate_special)
thread1.start()
thread2.start()
thread3.start()
thread1.join()
thread2.join()
thread3.join()