
# Try, Except, Else and Finally

try:
    number = int(input("Enter a number: "))

    result = 100 / number

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

except ValueError:
    print("Error: Please enter a valid number.")

else:
    print("Result is:", result)
    print("No error occurred.")

finally:
    print("Program has finished.")
