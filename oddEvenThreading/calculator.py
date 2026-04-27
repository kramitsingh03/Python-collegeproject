import threading

def add(a,b):
    sum = a+b
    print("sum ",sum)

def sub(a,b):
    diff = a - b
    print("difference: ",diff)

def multiply(a,b):
    product = a*b
    print("product :",product)

def divide(a,b):
    if b==0:
        print("can't divide")
    else:
        ans = a/b
        print("division :",a/b)

if __name__ == "__main__":
    print("1.addition \n 2.subtraction \n 3.multiplication \n 4. division ")
    apply = int(input("Enter number :"))

    arg1 = int(input("Enter first number "))
    arg2 = int(input("Enter second number "))
    if apply == 1:
        t1 = threading.Thread(target=add,args=(arg1,arg2,))
        t1.start()
        t1.join()
    elif apply == 2:
        t2 = threading.Thread(target=sub,args=(arg1,arg2,))
        t2.start()
        t2.join()

    elif apply == 3:
        t3 = threading.Thread(target=multiply,args=(arg1,arg2,))
        t3.start()
        t3.join()

    elif apply == 4:
        t4 = threading.Thread(target=divide, args=(arg1, arg2,))
        t4.start()
        t4.join()
    else:
        print("invalid")