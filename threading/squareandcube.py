import threading
def print_cube(num):
    print("Cube:",num*num*num) #This is the string template where {} serves as a placeholder for the value to be inserted. .format(num * num * num): This part of the expression specifies that the value of num * num * num will replace the {} placeholder in the string template.
def print_square(num):
    print("Square: {}" .format(num * num))
def printName():
    print(f"my name is amit kumar")
if __name__ =="__main__":
    shivangi = threading.Thread(target=printName)


    t1 = threading.Thread(target=print_square, args = (int(input("Enter number: ")),)) #here args are argument 
    t2 = threading.Thread(target=print_cube, args=(int(input("Enter number: ")),))
    t1.start()
    t2.start()
    shivangi.start()

    t1.join()
    t2.join()
    shivangi.join()
    print("Well Done!") 