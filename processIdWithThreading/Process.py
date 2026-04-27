import threading
import os
def print_details():
    thread_name = threading.current_thread().name
    process_id = os.getpid()
    print(f"Thread name : {thread_name} , process ID : {process_id}")

if __name__ == "__main__":
    print("Main Thread Id :", threading.current_thread().ident)
    for i in range(5):
        thread = threading.Thread(target = print_details)
        thread.start()