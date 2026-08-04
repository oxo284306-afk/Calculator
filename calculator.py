def calculate(num1, op, num2):
    if op == '+':
        return num1 + num2
    elif op == '-':
        return num1 - num2
    elif op == '*':
        return num1 * num2
    elif op == '/':
        if num2 != 0:
            return num1 / num2
        else:
            return "Cannot divide by zero!"
    else:
        return "Invalid operation!"

def main():
    print("=== Calculator ===\n")
    while True:
        print("\n1. New Calculation \n2. View History \n3. Exit")
        choice = input("\nChoose a calculation: ")
        if choice == '1':
            num1 = float(input("\nEnter first number: "))
            op = input("Enter operation(+, -, *, /): ")
            num2 = float(input("Enter second number: "))
            resulte = calculate(num1, op, num2)
            print("Result: ", resulte)

            with open("history.txt", 'a') as file:
                file.write(f"{num1} {op} {num2} = {resulte}\n")
            continue
        elif choice == '2':
            try:
                with open("history.txt", "r") as file:
                    history = file.readlines()
                    if not history:
                        print("\nNo history found.")
                    else:
                        print("\n=== History ===\n")
                        for line in file:
                            print(line.strip())
            except FileNotFoundError:
                print("No history found.")
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


main()
