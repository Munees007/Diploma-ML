def find_big_small(a, b, c):
    if a>b and a>c:
        big = a
    elif b>c:
        big = b
    else:
        big = c
    
    if a<b and a<c:
        small = a
    elif b<c:
        small = b
    else:
        small = c
    return f"Biggest = {big}, Smallest = {small}"

def main():
    while True:
        try:
            print("\tBIGGEST & SMALLEST FINDER")
            a = int(input("Enter num1: "))
            b = int(input("Enter num2: "))
            c = int(input("Enter num3: "))
            print(find_big_small(a, b, c))
        except Exception as e:
            print(f"Error: {e}")
        finally:
            if input("Do you want to continue (Y/N): ").lower()[0] != 'y':
                break
    print("\tTHANK YOU")

main()
