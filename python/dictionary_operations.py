def dict_operations():
    my_dict = {}
    while True:
        choice = input("\n1. Add Key-Value\n2. Remove Key\n3. Display\n4. Exit\nEnter choice: ")
        if choice == '1':
            key = input("Enter key: ")
            value = input("Enter value: ")
            my_dict[key] = value
        elif choice == '2':
            key = input("Enter key to remove: ")
            if key in my_dict:
                del my_dict[key]
            else:
                print("Key not found!")
        elif choice == '3':
            print(f"Current Dictionary: {my_dict}")
        elif choice == '4':
            return "Dictionary Operations Finished"
        else:
            print("Invalid Choice!")

def main():
    print("\tDICTIONARY OPERATIONS")
    print(dict_operations())
    print("\tTHANK YOU")

main()
