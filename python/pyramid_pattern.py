def pyramid(rows):
    result = ""
    for i in range(1, rows+1):
        col = 1
        for k in range(i,rows+1):
            result += " "
        for j in range(1,col+i):
            result += "* "
        result += "\n"
    return result
def main():
    while True:
        try:
            print("\tPYRAMID PATTERN")
            rows = int(input("Enter number of rows: "))
            print(pyramid(rows))
        except Exception as e:
            print(f"Error: {e}")
        finally:
            if input("Do you want to continue (Y/N): ").lower()[0] != 'y':
                break
    print("\tTHANK YOU")

main()
