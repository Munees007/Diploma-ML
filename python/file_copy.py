def copyFile(src, dest):
    try:
        with open(src, 'r') as fsrc:
            content = fsrc.read()
        with open(dest, 'w') as fdest:
            fdest.write(content)
        return f"File copied successfully from '{src}' to '{dest}'."
    except FileNotFoundError:
        return f"Error: Source file '{src}' not found."
    except Exception as e:
        return f"Error during file copy: {e}"

def main():
    while True:
        try:
            print("\tFILE COPY")
            src = input("Enter source file path: ").strip()
            dest = input("Enter destination file path: ").strip()
            print(copyFile(src, dest))
        except Exception as e:
            print(f"Unexpected error: {e}")
        finally:
            if input("Do you want to copy another file? (Y/N): ").lower() != 'y':
                break
    print("\tTHANK YOU")

main()