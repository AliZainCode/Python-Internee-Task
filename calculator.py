def calculator():
    
    print("Simple Calculator")

    while True:
        try:
            num1 = input("Enter first number: ")
            num1 = float(num1)

            operator = input("Enter operator (+, -, *, /): ")

            num2 = input("Enter second number: ")
            num2 = float(num2)

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    print("Error: Division by zero is not allowed ")
                    continue
                result = num1 / num2
            else:
                print("Invalid operator ")
                continue

            print(f"Result: {result}\n")

        except ValueError:
            print("Invalid input! Please enter numeric values.\n")


calculator()
