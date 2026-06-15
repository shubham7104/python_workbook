'''
The program that you create for this exercise will begin by reading the cost of a meal
ordered at a restaurant from the user. Then your program will compute the tax and
tip for the meal. Use your local tax rate when computing the amount of tax owing.
Compute the tip as 18 percent of the meal amount (without the tax). The output from
your program should include the tax amount, the tip amount, and the grand total for
the meal including both the tax and the tip. Format the output so that all of the values
are displayed using two decimal places.
'''
total_item = int(input("Total Items: "))
total_cost = list()
for i in range(total_item):
    items = int(input("Enter the cost:" ))
    total_cost.append(items)
print(f"\tBill: {sum(total_cost)}")
print(f"\tTax(18%): {sum(total_cost)+(sum(total_cost)*0.18)}")
print(f"\tTip(18%): {sum(total_cost)+(sum(total_cost)*0.18)}")
print(f"\tTotal Bill: {round(2*((sum(total_cost))+((sum(total_cost))*0.18)),2)}")