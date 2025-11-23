def isArmstrong(n):
    digit = len(str(n))
    res = 0
    temp = n
    while n != 0:
        rem = n % 10
        res += pow(rem,digit)
        n //= 10
    if temp == res:
        return f"The Given number {temp} is an armstrong number"
    return f"The Given number {temp} is not an armstrong number"
def main():
    while True:
        try:
            print("\tARMSTRONG NUMBER CHECKING")
            n = int(input("Enter a number:"))
            print(isArmstrong(n))
        except Exception as e:
            print(f"Error: {e}")
        finally:
            if input("Did you want to continue (Y/N):").lower() != 'y':
                break
    print("\tTHANK YOU")
main()