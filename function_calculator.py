"""
Filename: function_calculator.py
Author: <Givens, CJ>
Created: <MM/DD/YYYY>
Instructor: Holtslander
"""

def add(a,b):
    return a + b

def subtraction (a,b):
    return a - b

def multiplication (a,b):
    product = 0
    for i in range(b):
        product = add(product , a)
    return product

def division (a,b):
    remainder = a
    quotient = 0
    while remainder >= b:
        remainder = subtraction(remainder , b)
        quotient = add(quotient , 1)
    return remainder,quotient

def main():
    print("This program provides the functionality of a four-function calculator.\n"
          "The program will take two user-generated numbers and one of the four basic arithmetic operations\n"
          "(addition, subtraction, multiplication, and division), then perform the desired operation on the\n"
          "two numbers.")

    running = "y"
    while running == "y":
        num1 = int(input("\nPlease enter your first number on the line below.\n"))

        op = input("Please enter your desired operation.\n"
                   "For addition please input: +\n"
                   "For subtraction please input: -\n"
                   "For multiplication please input: *\n"
                   "For division please input: /\n")

        num2 = int(input("Please enter your second number on the line below.\n"))

        # Move all calculations to your functions above
        # You should only be printing the results of your functions down here
        if op == "+":
            ans = add(num1, num2) 
            print(f"{num1} + {num2} = {ans}")
        elif op == "-":
            ans = subtraction(num1, num2)
            print(f"{num1} - {num2} = {ans}")
        elif op == "*":
            ans = multiplication (num1, num2)
            print(f"{num1} * {num2} = {ans}")
        elif op == "/":
            ans1, ans2 = division (num1, num2)
            print(f"{num1} / {num2} = {ans1}R{ans2}")
        else:
            print(f"Operation: {op} is not supported.")

        running = input("\nPreform another calculation? [y/N]\n")

    print(f"\nThank you for using the four-function calculator.\n")

if __name__ == "__main__":
    main()