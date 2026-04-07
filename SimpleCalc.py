while True:
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        break   # ✅ exit loop when input is valid
    except ValueError:
        print("Invalid input. Enter numbers only.")

# Operator validation loop
while True:
    op = input("Choose operation (+, -, *, /): ")
    if op in ["+", "-", "*", "/"]:
        break
    else:
        print("Invalid operator! Try again.")

# Perform operation
if op == "+":
    print("Result:", num1 + num2)
elif op == "-":
    print("Result:", num1 - num2)
elif op == "*":
    print("Result:", num1 * num2)
elif op == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error! Division by zero.")