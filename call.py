
print("===== SIMPLE PYTHON CALCULATOR =====")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("\nChoose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")

choice = input("Enter your choice: ")

# Dictionary of operations
operations = {
    "1": num1 + num2,
    "2": num1 - num2,
    "3": num1 * num2,
    "4": num1 / num2 if num2 != 0 else "Cannot divide by zero"
}

# Display result
print("Result =", operations.get(choice, "Invalid choice"))
