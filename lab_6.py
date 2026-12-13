
import os

def problem_1():
    print("\n--- Problem 1: ZeroDivisionError ---")
    try:
        result = 10 / 0
        print("Result:", result)
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    else:
        print("No exception occurred.")
    finally:
        print("Program ended.")


def problem_2():
    print("\n--- Problem 2: Arithmetic with exception handling ---")
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        op = input("Enter operation (+, -, *, /, //, %, **): ").strip()

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            result = a / b
        elif op == "//":
            result = a // b
        elif op == "%":
            result = a % b
        elif op == "**":
            result = a ** b
        else:
            print("Unsupported operation.")
            return

    except ValueError:
        print("Invalid input! Please enter numeric values only.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except OverflowError:
        print("The result is too large to represent.")
    else:
        print(f"{a} {op} {b} = {result}")
    finally:
        print("Operation finished.")


def problem_3():
    print("\n--- Problem 3: IndexError and ValueError ---")
    items = ["apple", "banana", "cherry", "date", "elderberry"]
    print("List:", items, f"(valid indices: 0 to {len(items) - 1})")

    try:
        index = int(input("Enter an index: "))
        print("Element at index", index, "is:", items[index])
    except ValueError:
        print("Invalid input! Index must be an integer.")
    except IndexError:
        print("Index out of range! Please enter a valid index.")
    finally:
        print("Done.")

def create_file(path):
    """Mode 'x': create a new file. Fails if it already exists."""
    try:
        with open(path, "x", encoding="utf-8") as file:
            file.write("")
        print(f"File created: {path}")
    except FileExistsError:
        print("Error: The file already exists.")
    except FileNotFoundError:
        print("Error: The directory does not exist.")
    except PermissionError:
        print("Error: Permission denied.")


def write_file(path):
    """Mode 'w': write text (overwrites existing content)."""
    text = input("Enter text to write: ")
    try:
        with open(path, "w", encoding="utf-8") as file:
            file.write(text + "\n")
        print("Text written successfully (old content replaced).")
    except FileNotFoundError:
        print("Error: The directory does not exist.")
    except PermissionError:
        print("Error: Permission denied.")


def append_file(path):
    """Mode 'a': append text at the end."""
    text = input("Enter text to append: ")
    try:
        with open(path, "a", encoding="utf-8") as file:
            file.write(text + "\n")
        print("Text appended successfully.")
    except FileNotFoundError:
        print("Error: The directory does not exist.")
    except PermissionError:
        print("Error: Permission denied.")


def read_file(path):
    """Mode 'r': read the whole file."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            content = file.read()
        print("----- File content -----")
        print(content if content else "(file is empty)")
        print("------------------------")
    except FileNotFoundError:
        print("Error: The file or directory does not exist.")
    except PermissionError:
        print("Error: Permission denied.")
    except IsADirectoryError:
        print("Error: That path is a directory, not a file.")


def problem_4():
    print("\n--- Problem 4: File operations ---")
    directory = input("Enter directory path (press Enter for current folder): ").strip()
    filename = input("Enter file name (e.g. notes.txt): ").strip()

    if not filename:
        print("File name cannot be empty.")
        return

    path = os.path.join(directory, filename) if directory else filename

    while True:
        print(f"\nCurrent file: {path}")
        print("1. Create new file")
        print("2. Write (overwrite)")
        print("3. Append")
        print("4. Read")
        print("0. Back to main menu")
        choice = input("Choose: ").strip()

        if choice == "1":
            create_file(path)
        elif choice == "2":
            write_file(path)
        elif choice == "3":
            append_file(path)
        elif choice == "4":
            read_file(path)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def main():
    actions = {"1": problem_1, "2": problem_2, "3": problem_3, "4": problem_4}

    while True:
        print("\n===== Lab 06: Exception Handling and File Operations =====")
        print("1. Problem 1 - ZeroDivisionError")
        print("2. Problem 2 - Arithmetic with ValueError/ZeroDivisionError")
        print("3. Problem 3 - IndexError / ValueError on list access")
        print("4. Problem 4 - File operations")
        print("0. Exit")
        choice = input("Select a problem: ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
