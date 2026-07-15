#Week 3 Assignment
#Topic: Build a Menu-Driven Calculator
print("--- Menu-Driven Calculator ---")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")
print("5. Exit")
#user's choice
choice = input("Enter your choice (1-5): ")
if choice == '5':
    print("Exiting the calculator. Goodbye!")
elif choice in ['1', '2', '3', '4']:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    if choice == '1':
        result = num1 + num2
        print(f"RESULT: {num1} + {num2} = {result}")
    elif choice=='2':
            result = num1 - num2
            print(f"RESULT: {num1} - {num2} = {result}")
    elif choice=='3':
            result=num1*num2
            print(f"RESULT:{num1} * {num2} = {result}")
    elif choice=='4':
        #handle division by zero
        if num2 == 0:
                print("Error: Division by zero is not allowed.")
        else:
                result = num1 / num2
                print(f"RESULT: {num1} / {num2} = {result}")
    elif choice=='5':
      print(--------EXITING CALCULATOR--------)
            print("exiting calculator!")

