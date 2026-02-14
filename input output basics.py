#Taking input from user
name=input("Enter your name: ")
age=int(input("Enter your age: "))
print(f"my name is {name} and my age is {age}")

#INPUT ALWAYS RETURN STRING(Even if we enter num)
age=input("enter your age: ")
#it will store as string not num so we use type casting to convert it into string

#String to Integer
age=int(age)
print(age + 5)


#PRACTICE QUESTION
#1.AGE CAL
age=int(input("enter your age: "))
future_age=age+5
print(future_age)

#2.GREETING PROGRAM
name=input("Enter your name: ")
print(f'Welcome {name}')

#ADD TWO NUM
num1=int(input("enter first number"))
num2=int(input("enter second number"))
num=num1+num2
print(num)
