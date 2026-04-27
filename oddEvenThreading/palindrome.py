import threading

def checkPalindrome(s):
    print(s)
    if s[::-1] == s:
        print("palindrome")
    else:
        print("not a palindrome")

if __name__ == "__main__":
    string = input("Enter string ")
    t1 = threading.Thread(target=checkPalindrome,args=(string,))
    t1.start()
    
    t1.join()
        