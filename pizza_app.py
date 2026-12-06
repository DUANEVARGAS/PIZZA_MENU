
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os

# =====================================
# 1. MENU DATA
# =====================================

pizza = {
    "1": ("HAWAIIAN", 250, "hawaiian.png"),
    "2": ("PEPPERONI", 300, "pepperoni.png"),
    "3": ("CHEESE", 220, "cheese.png"),
    "4": ("SUPREME", 350, "supreme.png")
}

burger = {
    "1": ("REGULAR", 50, "regular.png"),
    "2": ("CHEESE BURGER", 60, "cheeseburger.png"),
    "3": ("ALAKING BURGER", 70, "alaking.png"),
    "4": ("CHICKEN BURGERKING", 110, "chicken.png")
}

# =====================================
# 2. COLORS
# =====================================

BG = "#FFF7ED"
RED = "#7F1D1D"
DARK_RED = "#581C1C"
WHITE = "#FFFFFF"
TEXT = "#333333"
LIGHT_RED = "#FEE2E2"

# =====================================
# 3. MAIN WINDOW
# =====================================

root = tk.Tk()
root.title("Duane's Pizza Shop")
root.geometry("1050x760")
root.minsize(850, 650)
root.configure(bg=BG)

# =====================================
# 4. ORDER VARIABLES
# =====================================

cart = []
selected_item = None
selected_category = "Pizza"
order_finished = False
image_refs = []

# =====================================
# 5. HEADER
# =====================================

header = tk.Frame(root, bg=RED, height=105)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="DUANE'S PIZZA SHOP",
    font=("Arial", 25, "bold"),
    bg=RED,
    fg=WHITE
).pack(pady=(17, 3))

tk.Label(
    header,
    text="Fresh Pizza. Delicious Burgers.",
    font=("Arial", 11),
    bg=RED,
    fg="#FDE8D0"
).pack()

# =====================================
# 6. CUSTOMER SECTION
# =====================================

customer_frame = tk.Frame(root, bg=BG, padx=20, pady=10)
customer_frame.pack(fill="x")

tk.Label(
    customer_frame,
    text="CUSTOMER NAME:",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg=RED
).pack(side="left")

name_entry = tk.Entry(
    customer_frame,
    font=("Arial", 11),
    width=30
)
name_entry.pack(side="left", padx=10)

# =====================================
# 7. MAIN CONTENT
# =====================================

main_frame = tk.Frame(root, bg=BG, padx=20, pady=5)
main_frame.pack(fill="both", expand=True)

# LEFT SIDE - FOOD MENU

left_frame = tk.Frame(main_frame, bg=BG)
left_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))

tk.Label(
    left_frame,
    text="OUR MENU",
    font=("Arial", 18, "bold"),
    bg=BG,
    fg=RED
).pack(anchor="w", pady=10)

# Category selector

category_var = tk.StringVar(value="Pizza")

category_box = ttk.Combobox(
    left_frame,
    textvariable=category_var,
    values=["Pizza", "Burger"],
    state="readonly",
    font=("Arial", 11),
    width=20
)
category_box.pack(anchor="w", pady=5)

# Food cards container

menu_grid = tk.Frame(left_frame, bg=BG)
menu_grid.pack(fill="both", expand=True, pady=10)

# Selected item display

selected_label = tk.Label(
    left_frame,
    text="Select a food item",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=RED
)
selected_label.pack(anchor="w", pady=5)

# Quantity

quantity_frame = tk.Frame(left_frame, bg=BG)
quantity_frame.pack(anchor="w", pady=5)

tk.Label(
    quantity_frame,
    text="Quantity:",
    font=("Arial", 10, "bold"),
    bg=BG
).pack(side="left", padx=(0, 10))

quantity_box = tk.Spinbox(
    quantity_frame,
    from_=1,
    to=100,
    width=8,
    font=("Arial", 11)
)
quantity_box.pack(side="left")

# =====================================
# 8. SELECT FOOD
# =====================================

def select_food(item, price, category):

    global selected_item

    selected_item = {
        "name": item,
        "price": price,
        "category": category
    }

    selected_label.config(
        text=f"Selected: {item} - ₱{price}"
    )


# =====================================
# 9. DISPLAY FOOD MENU
# =====================================

def display_menu(event=None):

    global selected_item

    selected_item = None
    selected_label.config(text="Select a food item")

    for widget in menu_grid.winfo_children():
        widget.destroy()

    image_refs.clear()

    if category_var.get() == "Pizza":
        menu = pizza
        category = "Pizza"
        emoji = "🍕"
    else:
        menu = burger
        category = "Burger"
        emoji = "🍔"

    for index, (number, details) in enumerate(menu.items()):

        item, price, image_name = details

        row = index // 2
        column = index % 2

        card = tk.Frame(
            menu_grid,
            bg=WHITE,
            padx=8,
            pady=8,
            highlightbackground="#E5D5C8",
            highlightthickness=1
        )

        card.grid(
            row=row,
            column=column,
            padx=7,
            pady=7,
            sticky="nsew"
        )

        menu_grid.grid_columnconfigure(column, weight=1)
        menu_grid.grid_rowconfigure(row, weight=1)

        image_path = os.path.join(
            "images",
            image_name
        )

        try:
            food_image = Image.open(image_path)
            food_image = food_image.resize((145, 90))
            photo = ImageTk.PhotoImage(food_image)

            image_refs.append(photo)

            image_label = tk.Label(
                card,
                image=photo,
                bg=WHITE
            )

        except Exception:
            image_label = tk.Label(
                card,
                text=emoji,
                font=("Arial", 42),
                bg=WHITE,
                width=8,
                height=2
            )

        image_label.pack(pady=5)

        tk.Label(
            card,
            text=item,
            font=("Arial", 10, "bold"),
            bg=WHITE,
            fg=TEXT
        ).pack()

        tk.Label(
            card,
            text=f"₱{price}",
            font=("Arial", 11, "bold"),
            bg=WHITE,
            fg=RED
        ).pack(pady=3)

        tk.Button(
            card,
            text="SELECT",
            bg=RED,
            fg=WHITE,
            activebackground=DARK_RED,
            activeforeground=WHITE,
            relief="flat",
            cursor="hand2",
            command=lambda i=item, p=price, c=category:
                select_food(i, p, c)
        ).pack(fill="x", pady=5)


category_box.bind(
    "<<ComboboxSelected>>",
    display_menu
)

display_menu()

# =====================================
# 10. RIGHT SIDE - SHOPPING CART
# =====================================

right_frame = tk.Frame(
    main_frame,
    bg=WHITE,
    padx=15,
    pady=15,
    width=350
)
right_frame.pack(side="right", fill="both", padx=(10, 0))
right_frame.pack_propagate(False)

tk.Label(
    right_frame,
    text="YOUR SHOPPING CART",
    font=("Arial", 15, "bold"),
    bg=WHITE,
    fg=RED
).pack(anchor="w", pady=(5, 15))

# Cart list

cart_list = tk.Listbox(
    right_frame,
    font=("Arial", 10),
    height=13,
    bg="#FFFAF5",
    fg=TEXT,
    selectbackground=RED,
    relief="flat"
)
cart_list.pack(fill="both", expand=True, pady=5)

# =====================================
# 11. TOTALS
# =====================================

total_frame = tk.Frame(right_frame, bg=WHITE)
total_frame.pack(fill="x", pady=15)

subtotal_label = tk.Label(
    total_frame,
    text="Subtotal: ₱0.00",
    font=("Arial", 11),
    bg=WHITE,
    fg=TEXT
)
subtotal_label.pack(anchor="w", pady=3)

discount_label = tk.Label(
    total_frame,
    text="Discount: ₱0.00",
    font=("Arial", 11),
    bg=WHITE,
    fg=TEXT
)
discount_label.pack(anchor="w", pady=3)

final_label = tk.Label(
    total_frame,
    text="TOTAL: ₱0.00",
    font=("Arial", 15, "bold"),
    bg=WHITE,
    fg=RED
)
final_label.pack(anchor="w", pady=8)

# =====================================
# 12. UPDATE CART
# =====================================

def update_cart():

    cart_list.delete(0, tk.END)

    subtotal = 0

    for order in cart:

        cart_list.insert(
            tk.END,
            f"{order['qty']} x {order['name']} - "
            f"₱{order['total']:.2f}"
        )

        subtotal += order["total"]

    discount = subtotal * 0.10 if subtotal >= 1000 else 0

    final_total = subtotal - discount

    subtotal_label.config(
        text=f"Subtotal: ₱{subtotal:.2f}"
    )

    discount_label.config(
        text=f"Discount: ₱{discount:.2f}"
    )

    final_label.config(
        text=f"TOTAL: ₱{final_total:.2f}"
    )

# =====================================
# 13. ADD TO CART
# =====================================

def add_to_cart():

    global order_finished

    if order_finished:
        messagebox.showwarning(
            "Order Finished",
            "Please start a new order first."
        )
        return

    if not name_entry.get().strip():
        messagebox.showwarning(
            "Missing Name",
            "Please enter your customer name."
        )
        return

    if selected_item is None:
        messagebox.showwarning(
            "No Selection",
            "Please select a food item."
        )
        return

    try:
        quantity = int(quantity_box.get())

        if quantity < 1:
            raise ValueError

    except ValueError:
        messagebox.showwarning(
            "Invalid Quantity",
            "Enter a valid quantity."
        )
        return

    item = selected_item["name"]
    price = selected_item["price"]

    total = price * quantity

    cart.append({
        "name": item,
        "price": price,
        "qty": quantity,
        "total": total
    })

    update_cart()

    messagebox.showinfo(
        "Added to Cart",
        f"{quantity} x {item} added successfully!"
    )

# =====================================
# 14. REMOVE CART ITEM
# =====================================

def remove_item():

    selection = cart_list.curselection()

    if not selection:
        messagebox.showwarning(
            "No Selection",
            "Select an item to remove."
        )
        return

    cart.pop(selection[0])

    update_cart()

# =====================================
# 15. CLEAR CART
# =====================================

def clear_cart():

    if not cart:
        return

    confirm = messagebox.askyesno(
        "Clear Cart",
        "Are you sure you want to remove all items?"
    )

    if confirm:
        cart.clear()
        update_cart()

# =====================================
# 16. FINISH ORDER
# =====================================

def finish_order():

    global order_finished

    if not cart:
        messagebox.showwarning(
            "Empty Cart",
            "Please add an item first."
        )
        return

    subtotal = sum(item["total"] for item in cart)

    discount = subtotal * 0.10 if subtotal >= 1000 else 0

    final_total = subtotal - discount

    name = name_entry.get().strip()

    receipt = (
        "DUANE'S PIZZA SHOP\n"
        "--------------------------\n"
        f"Customer: {name}\n\n"
    )

    for item in cart:
        receipt += (
            f"{item['qty']} x {item['name']} "
            f"= ₱{item['total']:.2f}\n"
        )

    receipt += (
        "\n--------------------------\n"
        f"Subtotal: ₱{subtotal:.2f}\n"
        f"Discount: ₱{discount:.2f}\n"
        f"FINAL TOTAL: ₱{final_total:.2f}\n\n"
        "Thank you for ordering!"
    )

    messagebox.showinfo(
        "Order Receipt",
        receipt
    )

    order_finished = True

# =====================================
# 17. NEW ORDER
# =====================================

def new_order():

    global order_finished

    confirm = messagebox.askyesno(
        "New Order",
        "Start a new customer's order?"
    )

    if not confirm:
        return

    cart.clear()

    update_cart()

    name_entry.delete(0, tk.END)

    quantity_box.delete(0, tk.END)
    quantity_box.insert(0, "1")

    selected_label.config(
        text="Select a food item"
    )

    order_finished = False

    messagebox.showinfo(
        "New Order",
        "Ready for the next customer!"
    )

# =====================================
# 18. CART BUTTONS
# =====================================

tk.Button(
    right_frame,
    text="REMOVE SELECTED",
    font=("Arial", 10, "bold"),
    bg="#D97706",
    fg=WHITE,
    relief="flat",
    cursor="hand2",
    command=remove_item
).pack(fill="x", pady=4, ipady=7)

tk.Button(
    right_frame,
    text="CLEAR CART",
    font=("Arial", 10, "bold"),
    bg="#6B7280",
    fg=WHITE,
    relief="flat",
    cursor="hand2",
    command=clear_cart
).pack(fill="x", pady=4, ipady=7)

tk.Button(
    right_frame,
    text="ADD TO ORDER",
    font=("Arial", 10, "bold"),
    bg=RED,
    fg=WHITE,
    activebackground=DARK_RED,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    command=add_to_cart
).pack(fill="x", pady=4, ipady=8)

tk.Button(
    right_frame,
    text="FINISH ORDER",
    font=("Arial", 10, "bold"),
    bg=DARK_RED,
    fg=WHITE,
    relief="flat",
    cursor="hand2",
    command=finish_order
).pack(fill="x", pady=4, ipady=8)

tk.Button(
    right_frame,
    text="NEW ORDER",
    font=("Arial", 10, "bold"),
    bg="#166534",
    fg=WHITE,
    relief="flat",
    cursor="hand2",
    command=new_order
).pack(fill="x", pady=4, ipady=8)

# =====================================
# 19. RUN APPLICATION
# =====================================

root.mainloop()
