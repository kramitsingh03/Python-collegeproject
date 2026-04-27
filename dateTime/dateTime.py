import threading
import datetime

def generate_date():
    current_date = datetime.datetime.now()
    print("current date :",current_date)

def generate_time():
    current_time = datetime.datetime.now().time()
    print("current time :",current_time)

if __name__ == "__main__":
    t1 = threading.Thread(target=generate_date)
    t2 = threading.Thread(target=generate_time)

    t1.start()
    t2.start()
    t1.join()
    t2.join()