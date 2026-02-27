num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
operation=input("Enter the operation (+, -, *, /): ")
if operation == "+":
    result=num1+num2
    print("The result is: ", result)
elif operation == "-":
    result=num1-num2
    print("The result is: ", result)
elif operation == "*":
    result=num1*num2
    print("The result is: ", result)
elif operation == "/":    
    if num2 != 0:
        result=num1/num2
        print("The result is: ", result)
    else:
        print("Error: Division by zero is not allowed.")
else:        
    print("Invalid operator")
if result > 0:
    print("The result is positive.")
elif result < 0:
    print("The result is negative.")
else:
    print("The result is zero.")