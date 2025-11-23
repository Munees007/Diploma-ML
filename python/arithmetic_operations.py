def arith(m,n,op):
    if op == '+':
        return f"{m} + {n} = {m+n}"
    elif op == '-':
        return f"{m} - {n} = {m-n}"
    elif op == '*':
        return f"{m} * {n} = {m*n}"
    elif op == '/':
        return f"{m} / {n} = {m/n}"
    else:
        raise ValueError("Invalid Operator")
def main():
    while True:
        try:
            print("\tARITHMETIC OPERATIONS")
            m = int(input("Enter num1:"))
            n = int(input("Enter num2:"))
            op = input("Enter operatior (+,-,*,/):")[0]
            print(arith(m,n,op))
        except Exception as e:
            print(f"Error: {e}")
        finally:
            if input("Did you want to continue (Y/N):").lower()[0] != 'y':
                break
    print("\tTHANK YOU")
main()