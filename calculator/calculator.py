def add(num1,num2):
    return num1+num2
def sub(num1,num2):
    return num1-num2
def product(num1,num2):
    return num1*num2
def divide(num1,num2):
    if num2==0:
        return "can't be divide"
    else:
        return num1/num2

if __name__ == "__main__":
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    choice = input("Enter choice (1/2/3/4): ")
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    if choice == '1':
        print(f"{num1} + {num2} = {add(num1, num2)}")
    elif choice == '2':
        print(f"{num1} - {num2} = {sub(num1, num2)}")
    elif choice == '3':
        print(f"{num1} * {num2} = {product(num1, num2)}")
    elif choice == '4':
        print(f"{num1} / {num2} = {divide(num1, num2)}")
    else:
        print("Invalid input")
