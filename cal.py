import math

def calculator():
    print("----- Simple Calculator -----")
    print("Operations: + , - , * , / , sqrt")
    print("Type 'exit' to quit")

    while True:
        op = input("\nEnter operation (+,-,*,/,sqrt): ").strip()

        if op == "exit":
            print("Exiting Calculator. Goodbye!")
            break

        if op == "sqrt":   # square root (under root)
            num = float(input("Enter number: "))
            if num < 0:
                print("Error: Cannot take square root of negative number")
            else:
                print("Result:", math.sqrt(num))

        elif op in ["+", "-", "*", "/"]:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if op == "+":
                    print("Result:", num1 + num2)
                elif op == "-":
                    print("Result:", num1 - num2)
                elif op == "*":
                    print("Result:", num1 * num2)
                elif op == "/":
                    if num2 == 0:
                        print("Error: Division by zero not allowed")
                    else:
                        print("Result:", num1 / num2)

            except ValueError:
                print("Invalid input! Please enter numbers only.")

        else:
            print("Invalid operation! Please try again.")
calculator()

        
