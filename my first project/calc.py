# Simple Python Calculator Program

def  calculate():
   
    print("--- Simple Python Calculator ---")
    try:
        num1 = float  (input("Enter first number: "))          # user input a number
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float (input("Enter second number: "))

        if operator == '+': result = num1 + num2        # user input a operator 
        elif operator == '-': result = num1 - num2
        elif operator == '*': result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                print("Error: Cannot divide by zero!")
                return
            result = num1 / num2
        else:
            print("Error: Invalid operator.")
            return

        print(f"Result: {num1} {operator} {num2} = {result}")
    except ValueError:                              # user enter a wrong value , its generate a error
        print("Error: Invalid numerical input.")

calculate()
1