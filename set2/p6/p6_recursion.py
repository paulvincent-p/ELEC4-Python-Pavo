# Name: Paul Vincent M. Pavo
# Section: IV-BSIT-B
# Activity: P6 - Recursion Toolkit
# Date: December 4, 2026

def factorial(n):
    # Base case: 0! is equal to 1. 
    # Recursive call: calculate (n - 1)!.
    if n == 0:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    # Base cases: the first two Fibonacci values are 0 and 1.
    # Recursive call: add the two previous Fibonacci values.
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def sum_numbers(n):
    # Base case: the sum up to 0 is 0.
    # Recursive call: add n to the sum of the numbers before it.
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


def search(items, target):
     # Base case: an empty list means the target was not found.
    if not items:
        return False

    # Compare values without considering uppercase or lowercase letters.
    if str(items[0]).casefold() == str(target).casefold():
        return True

    # Recursive call: search the remaining items.
    return search(items[1:], target)


def get_non_negative_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("\nPlease enter zero or a positive whole number.")
                continue
            return value
        except ValueError:
            print("\n!!! Invalid input. Please enter a whole number. !!!")


def run_factorial():
    number = get_non_negative_integer("\nEnter a number: ")
    print(f"\n{number}! = {factorial(number)}")


def run_fibonacci():
    terms = get_non_negative_integer("\nHow many Fibonacci terms should be displayed? ")
    print(f"\nFirst {terms} Fibonacci term(s):")
    sequence = []
    for index in range(terms):
        sequence.append(fibonacci(index))
    print(sequence)


def run_sum():
    number = get_non_negative_integer("\nEnter the last number: ")
    print(f"\nThe sum from 1 to {number} is {sum_numbers(number)}")


def run_search():
    raw_items = input("\nEnter list items separated by commas: ")
    items = [item.strip() for item in raw_items.split(",") if item.strip()]
    target = input("\nEnter the value to search for: ").strip()
    if search(items, target):
        print(f"\n{target} was found in the list.")
    else:
        print(f"\n{target} was not found in the list.")


def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====\n")
        print("[1] Factorial")
        print("[2] Fibonacci")
        print("[3] Sum of Numbers")
        print("[4] Search a List")
        print("[5] Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            run_factorial()
        elif choice == "2":
            run_fibonacci()
        elif choice == "3":
            run_sum()
        elif choice == "4":
            run_search()
        elif choice == "5":
            print("\nThank you for using the Recursion Toolkit!\n")
            break
        else:
            print("!!! Invalid choice. Please select from 1 to 5. !!!")


if __name__ == "__main__":
    main()
