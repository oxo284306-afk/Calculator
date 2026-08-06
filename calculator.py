import math 

def calculate(num1, op, num2):
    if op == '+':
        return num1 + num2
    elif op == '-':
        return num1 - num2
    elif op == '*':
        return num1 * num2
    elif op == '**':
        return num1 ** num2
    elif op == 'percent':
        return (num1 * num2) / 100
    elif op == 'sqrt':
        if num1 >= 0:
            return math.sqrt(num1)
        else:
            return "Cannot calculate square root of negative number!"
    elif op == '%':
        if num2 != 0:
            return num1 % num2
        else:
            return "Cannot Divide by zero!"
    elif op == '//':
        if num2 != 0:
            return num1 // num2
        else:
            return "Cannot Divide by zero!"
    elif op == '/':
        if num2 != 0:
            return num1 / num2
        else:
            return "Cannot divide by zero!"
    else:
        return "Invalid operation!"

def new_calculation():
    try:
        num1 = float(input("\nEnter first number: "))
    except ValueError:
        print("Invalid number!")
    op = input("Enter operation(+, -, *, /,**,//,%,sqrt,percent): ")
    if op == 'sqrt':
        result = calculate(num1, op, num2=None) 
    else:
        try:
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid number!")
        result = calculate(num1, op, num2)
    print("Result: ", result)

    with open("history.txt", 'a') as file:
        if op == 'sqrt':
            file.write(f"sqrt({num1}) = {result}\n")
        else:
            file.write(f"{num1} {op} {num2} = {result}\n")

def view_history():
    try:
        with open("history.txt", "r") as file:
            history = file.readlines()
            if not history:
                print("\nNo history found.")
            else:
                print("\n=== History ===\n")
                for i, line in enumerate(history, 1):
                    print(f"{i}. {line.strip()}")
    except FileNotFoundError:
        print("No history found.")
    
def clear_history():
    confirm = input("Are you sure you want to clear history?(y/n): ")
    if confirm.lower() != 'y':
        print("Operation cancelled")
    else:
        with open("history.txt", "w") as file:
            pass
        print("History cleared successfully")
        

def main():
    print("=== Calculator ===\n")
    while True:
        print("""
        1. New Calculation 
        2. View History 
        3. Clear History
        4. Exit
        """)
        choice = input("\nChoose an option: ")
        if choice == '1':
            new_calculation()
            
        elif choice == '2':
            view_history()

        elif choice == '3':
            clear_history()

        elif choice == '4':
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


main()
