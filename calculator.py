#simple calc that prompts user to enter
#1st no, operator(+,-,*,/)
#2nd no, -return output based on the values
#should display message if an invalid operator is entered
#incase an operator entered ain't among the 4 listed above
import operator

num1 = int(input("Enter the first number: "))
operator = input("Enter an operator +,-,*,/")
num2 = int(input("Enter a secondnumber:"))

if operator == "+":
    print(num1 + num2)

elif operator == "-":
    print(num1 - num2)

elif operator == "*":
    print(num1 * num2)

elif operator == "/":
    print(num1 / num2)

else:
    print("The entered operator not included above.")




