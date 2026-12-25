def Arithmetic(a, b):

    print("Addition is :", a + b)
    print("Subtraction is :", a - b)
    print("Multiplication is :", a * b)
    print("Divisible is :", a / b)



def main():
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))

    Arithmetic(a, b)


if __name__ == "__main__":
    main()