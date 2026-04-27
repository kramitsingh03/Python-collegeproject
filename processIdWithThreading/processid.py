#processid - multithreading
import threading
import os

def print_process_thread_info():
    # Get the process ID
    pid = os.getpid()

    # Get the current thread name
    thread_name = threading.current_thread().name

    print(f"Process ID: {pid}, Thread Name: {thread_name}")

def main():
    # Create and start multiple threads
    threads = []
    for i in range(5):
        thread = threading.Thread(target=print_process_thread_info)
        thread.start()
        threads.append(thread)

    # Wait for all threads to finish
    for thread in threads:
        thread.join()

if __name__ == "__main__":
    main()
