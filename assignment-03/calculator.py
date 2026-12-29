# Yuvarani 29.12.26 Assignment-03

# step 1 - INPUT

print("----------CALCULATOR----------")
first_num=input("enter the first number: ")
operation=input("enter Operator(+ - * / // % **): ")
second_num=input("enter the second number: ")
a=float(first_num)
b=float(second_num)
result=None

# step 2 - PROCESS

if operation == '+':
    result = a+b
elif operation == '-':
    result = a-b
elif operation == '*':
    result = a*b
elif operation == '**':
    result = a**b
elif operation in ('/','//','%'):
    if b==0:
        print("You can't divide by zero, Try with another number.")
    elif operation == '/':
        result = a/b
    elif operation =='//':
        result = a//b
    elif operation == '%':
        result = a%b
else:
    print(f'Unknown Operator: {operation}')

# step 3 - OUTPUT

if result is not None:
    if result == int(result):
        result = int(result)
    print(f'{first_num} {operation} {second_num} = {result}')
    print('Your Calculation is done..')


