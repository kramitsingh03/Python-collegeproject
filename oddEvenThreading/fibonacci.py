import threading

def fibonacci(n):
    fib_series = [0,1]
    for i in range(2,n):
        fib_series.append(fib_series[-1]+fib_series[-2])

    print(fib_series)


if __name__ == "__main__":
    t1 = threading.Thread(target=fibonacci , args = (int(input("Enter the number ")),))
    t1.start()
    t1.join()
