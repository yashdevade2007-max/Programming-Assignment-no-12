def Reverse(a):
    for i in range(a, 0, -1):
        print(i)

def main():
    a = int(input("Enter a number : "))

    Reverse(a)
    
if __name__ == "__main__":
    main()