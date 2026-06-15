'''
An online retailer sells two products: widgets and gizmos. Each widget weighs 75
grams. Each gizmo weighs 112 grams. Write a program that reads the number of
widgets and the number of gizmos in an order from the user. Then your program
should compute and display the total weight of the order.
'''
widgets = int(input("Number of Widgets: "))
gizmos = int(input("Number of gizmos: "))
print(f"\tTotal Qty of widgets: {widgets} and it's weight is {widgets*75} grams.")
print(f"\tTotal Oty of Gizmos is {gizmos} and it's weight is {gizmos*112} grams.")