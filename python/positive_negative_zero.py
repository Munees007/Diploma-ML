def check_number(num):
    if num > 0:
        return f"{num} is Positive"
    elif num < 0:
        return f"{num} is Negative"
    else:
        return f"{num} is Zero"

def main():
    while True:
        try:
            print("\tPOSITIVE / NEGATIVE / ZERO CHECK")
            num = int(input("Enter a number: "))
            print(check_number(num))
        except Exception as e:
            print(f"Error: {e}")
        finally:
            if input("Do you want to continue (Y/N): ").lower()[0] != 'y':
                break
    print("\tTHANK YOU")

main()
