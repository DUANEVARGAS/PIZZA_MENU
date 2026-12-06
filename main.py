pizza = {"1": ("HAWAIIAN", 250),
         "2": ("PEPPERONI", 300),
         "3": ("CHEESE", 220),
         "4": ("SUPREME", 350)}

burger = {"1": ("REGULAR", 50),
          "2": ("CHEESE BURGER", 60),
          "3": ("ALAKING BURGER", 70),
          "4": ("CHICKEN BURGERKING", 110)}

name = input("HELLO! What is your name?: ")
print(f"=== WELCOME TO DUANE'S PIZZA SHOP, {name}! ===")

order_total = 0

while True:
    order = input("Would you like a pizza or burger?: ").lower()

    if order == "pizza":
        menu = pizza
    elif order == "burger":
        menu = burger
    else:
        print("Sorry, we only have pizza or burger.")
        continue

    print(f"\n--- {order.upper()} MENU ---")
    for number, (item, price) in menu.items():
        print(f"{number}. {item} - {price}")

    choice = input("\nEnter item number: ")
    quantity = int(input("How many?: "))

    if choice not in menu:
        print("Invalid item number.")
        continue

    item, price = menu[choice]
    total_price = price * quantity
    order_total += total_price
    print(f"Added: {quantity} x {item} = {total_price:.2f}")

    again = input("Order more? (yes/no): ").lower()
    if again == "no":
        break

# after the loop: runs once
discount = order_total * 0.10 if order_total >= 1000 else 0
final_total = order_total - discount

print("\n--- ORDER SUMMARY ---")
print(f"Customer Name: {name}")
print(f"Subtotal: {order_total:.2f}")
print(f"Discount: {discount:.2f}")
print(f"Final Total: {final_total:.2f}")





