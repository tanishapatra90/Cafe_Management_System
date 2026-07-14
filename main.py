# Greet the Customer
print("Welcome to our Cafe!")
print("Enjoy our delicious food and have a great time!")


# Define the Menu of the Cafe
menu = {
    'Pizza' : 100,
    'Burger' : 120,
    'Coffee' : 80,
    'Tea' : 50,
    'Sandwich' : 70,
    'Pasta' : 150,
    'Salad' : 60,
    'French Fries' : 90
}
print("\n=== Cafe Menu ===")
for item, prize in menu.items():
    print(f"{item}: Rs. {prize}")

# take a variable to store the total order amount    
total_order = 0

item_1 = input("Enter the First item you want to order :")
if item_1 in menu:
    total_order += menu[item_1] # 0+50 = 50 store in total_order
    print("item_1 is added to your order")
else:
    print("Sorry, we don't have that item in our menu.")
    
another_order = input("Enter the second item you want to order?(Yes/No)")
if another_order == "Yes":
    item_2 = input("Enter the second item you want to order :")
    if item_2 in menu:
        total_order += menu[item_2] # 50+80 = 130 store in total_order
        print("item_2 is added to your order")
    else:
        print("Sorry, item_2 is not available in our menu.")

print(f"Your total order amount is: Rs. {total_order}")

