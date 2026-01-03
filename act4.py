n = int(input("Enter the range of prime number"))
if n > 1:
    for i in range(2,n):
        if n%i == 0:
            print("Not a prime Number")
        else:
            print(f"{n} is a prime number")
    else:
        print(f"{n} is not a prime number")