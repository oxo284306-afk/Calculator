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
            return "Cannot divide py zero!"
    else:
        return "Invalid operation!"

def main():
    print("=== Calculator ===\n")
    while True:

        num1 = float(input("Enter first number: "))
        op = input("Enter operation(+, -, *, /): ")
        num2 = float(input("Enter second number: "))

        result = calculate(num1, op, num2)
        print("Result: ", result)
        choice = input("Do you want another calculation?(y/n): ")
        if choice.lower() != 'y':
            print("Goodbye!")
            break

main()
