'''
Pretend that you have just opened a new savings account that earns 4 percent interest
per year. The interest that you earn is paid at the end of the year, and is added
to the balance of the savings account. Write a program that begins by reading the
amount of money deposited into the account from the user. Then your program should
compute and display the amount in the savings account after 1, 2, and 3 years. Display
each amount so that it is rounded to 2 decimal places.
'''
initial_amount = float(input("Intitial Amount: "))

year_one_amount = initial_amount + (initial_amount*4*1*0.01)
year_two_amount = year_one_amount + (year_one_amount*4*1*0.01)
year_three_amount = year_two_amount + (year_two_amount*4*1*0.01)

print("\tYear: Amount")
print(f"\tInitial Amount: {initial_amount}")
print(f"\tAmount after 1 year: {round(year_one_amount,2)}")
print(f"\tAmount after 2 year: {round(year_two_amount,2)}")
print(f"\tAmount after 3 year: {round(year_three_amount,2)}")