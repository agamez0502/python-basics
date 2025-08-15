# Prompt user to enter two numbers and print them out
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
print("You entered:", num1, "and", num2)

# Prompt user to choose an operation and print it out
operation = input("\nWhat operation do you want to do? (+, -, *, /): ")
print("You chose:", operation)

# Use conditionals to perform the chosen operation and print the result
result = None  # Set result variable to None
if operation == "+":
  result = num1 + num2
elif operation == "-":
  result = num1 - num2
elif operation == "*":
  result = num1 * num2
elif operation == "/":
  if num2 == 0:  # Check for division by zero
    print("Error: Cannot divide by zero!")
  else:  # Perform division if num2 is not zero
    result = num1 / num2
else:  # Input validation
  print("Invalid operation!")

if result is not None:
  print("\nThe result is:", result)