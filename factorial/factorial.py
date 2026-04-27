#write a python program to find the factorial of given number
def factorial(n):
    if n<0:
        return "factorial isn't defined for negative number "
    elif n==0:
        return 1
    else:
        fact = 1
        for i in range(1,n+1):
            fact = fact*i
        return fact

num = int(input("Enter the number :"))
print(f"factorial of {num} : {factorial(num)}")