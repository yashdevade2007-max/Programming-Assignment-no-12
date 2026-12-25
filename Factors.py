def factor(no):
    for i in range(1,no + 1):
        if (no % i == 0):
            print(i)

def main():
    no = int(input("enter the number"))

    factor(no)

if __name__ == "__main__":
    main()