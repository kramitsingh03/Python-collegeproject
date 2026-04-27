import threading

def armstrong(num):
    temp = num
    sum = 0
    while temp>0:
        digit = temp%10   #digit = 153 %10 3
        sum = sum + (digit**3)
        temp //=10 # 153/10 = 15
    if num == sum:
        print("armstrong number")
    else:
        print("not an armstrong number")

if __name__ == "__main__":
    t1 = threading.Thread(target=armstrong,args=(int(input("Enter number ")),))
    t1.start()
    t1.join()
