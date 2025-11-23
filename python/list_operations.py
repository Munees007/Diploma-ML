def list_operations():
    nums = []
    while True:
        choice = input("\n1. Add\n2. Remove\n3. Display\n4. Exit\nEnter choice: ")
        if choice == '1':
            val = input("Enter value to add: ")
            nums.append(val)
        elif choice == '2':
            val = input("Enter value to remove: ")
            if val in nums:
                nums.remove(val)
            else:
                print("Value not found!")
        elif choice == '3':
            print(f"Current List: {nums}")
        elif choice == '4':
            return "List Operations Finished"
        else:
            print("Invalid Choice!")

def main():
    print("\tLIST OPERATIONS")
    print(list_operations())
    print("\tTHANK YOU")

main()
