import threading

# If given number is greater than 1
def checkPrime(num):
    if num > 1:
        # Iterate from 2 to n // 2
        for i in range(2, num):
            if (num % i) == 0:
                print(num, "is not a prime number")
                break
        else:
            print(num, "is a prime number")
    else:
        print(num, "is not a prime number")

t1 = threading.Thread(target=checkPrime,args=(int(input("Enter number ")),))
t1.start()
t1.join()
