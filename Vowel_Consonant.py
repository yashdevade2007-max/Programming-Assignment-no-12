def check(a):
    if( a is "aeiouAEIOU"):
        print("Vowel")
    else:
        print("consonat")

def main():
    a = input("enter the character :")

    check(a)

if __name__ == "__main__":
    main()