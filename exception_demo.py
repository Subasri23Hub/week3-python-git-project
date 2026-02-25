# exception_demo.py

try:
    number = int(input("Enter number: "))
    result = 10 / number
    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Invalid input")

else:
    print("Success")

finally:
    print("Execution completed")