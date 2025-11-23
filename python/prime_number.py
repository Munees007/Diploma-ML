def isPrime(n):
    if n == 0 or n == 1:
        return f"{n} is prime nor composite number"
    else:
        for i in range(2,(n//2)+1):
            if n % i == 0:
                return f"{n} is not a prime number"
        return f"{n} is a prime number"
def main():
    while True:
        try:
            print("\tPRIME NUMBER CHECKING")
            n = int(input("Enter a number:"))
            print(isPrime(n))
        except Exception as e:
            print(f"Error: {e}")
        finally:
            if input("Did you want to continue (Y/N):").lower() != 'y':
                break
    print("\tTHANK YOU")
main()