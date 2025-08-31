menu={
    'pizza':60,
    'pasta':50,
    'burger':70,
    'salad':40,
    'coffee':80
}
print('welcome to our py restro')
print('pizza :Rs60\npasta :Rs50\nburger :Rs70\nsalad :Rs40\ncoffee :Rs80')

order_total=0
#item1
item1=input("enter the name of item you want to order:")
if item1 in menu:
    order_total+=menu[item1]
    print(f"your item{item1} has been added to your order")
else:
    print(f"order item:{item1} is not available yet")

#item2
another_order=input("do you want another order (Yes/No)")
if another_order=="yes":
    item2=input("enter your order:")
    if item2 in menu:
        order_total+=menu[item2]
        print(f'your item:{item2} has been added to your order')
    else:
        print(f"order item:{item2} is not available")
print(f"your total amount is:{order_total}")
