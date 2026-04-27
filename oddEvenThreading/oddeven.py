import threading

def check(num):
    if (num%2) == 0:
        print("even number")
    else:
        print("odd number")

if __name__ == "__main__":
    t1 =  threading.Thread(target=check,args=(int(input("Enter number ")),))
    t1.start()
    t1.join()