#Define the menu of restaurant 
menu = {
    'Pizza': 110,
    'Pasta': 120,
    'Burger':130,
    'Salad':170,
    'Coffee':80,
}

#Greeting

print("WELCOME TO Python Restanturant")
print('Pizza : Rs 110\nPasta : Rs 120\nBurger : Rs 130\nSalad: : Rs 170\nCoffee : Rs 80' )


order_total = 0 
#110 + 120  = 230
item_1 = input("Enter the nme of item you want to order = ")

if item_1 in menu:
    order_total += menu[item_1] #0 +50 
    print(f"Your item {item_1} has bees added to your order")

else:
    print(f"Ordered item {item_1} is not available yet !!")

another_order = input("DO you want to add another item? (Yes/No) ")
if another_order == "Yes":
    item_2 = input("Enter the name of second Item = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Item {item_2} has been added to Order")
    else:
        print(f"Ordered item {item_2} is not Avaialable!!")

print(f"The total amount of item to pay is {order_total} ")
