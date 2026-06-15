'''
Create a program that reads two integers, a and b, from the user. Your program should
compute and display:
• The sum of a and b
• The difference when b is subtracted from a
• The product of a and b
• The quotient when a is divided by b
• The remainder when a is divided by b
• The result of log10 a
• The result of a^(b)
Hint: You will probably find the log10 function in the math module helpful
for computing the second last item in the list.
'''
import math
first_num = int(input("First Number: "))
seconnd_num = int(input("Second Number: "))
print(f"The sum of {first_num} and {seconnd_num} is {first_num+seconnd_num}")
print(f"The difference when {seconnd_num} is subtracted from {first_num} is {first_num - seconnd_num}")
print(f"The product of {first_num} and {seconnd_num} is {first_num*seconnd_num}")
print(f"The quotient when {first_num} is divided by {seconnd_num} is {seconnd_num/first_num}")
print(f"The remainder when {first_num} is divided by {seconnd_num} is {seconnd_num%first_num}")
print(f"The sum of {first_num} and {seconnd_num} is {math.log10(first_num)}")
print(f"The result of {first_num}^({seconnd_num}) is {first_num**seconnd_num}")