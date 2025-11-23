def tuple_operations():
    data = tuple(input("Enter values (comma separated): ").split(","))
    return f"Tuple: {data}\nLength: {len(data)}\nFirst Element: {data[0] if data else 'N/A'}"

def main():
    while True:
        try:
            print("\tTUPLE OPERATIONS")
            print(tuple_operations())
        except Exception as e:
            print(f"Error: {e}")
        finally:
            if input("Do you want to continue (Y/N): ").lower()[0] != 'y':
                break
    print("\tTHANK YOU")

main()
