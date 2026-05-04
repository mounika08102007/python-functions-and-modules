cart = [
    ("Laptop", 1, 45000),
    ("Mouse", 2, 500),
    ("Keyboard", 1, 1500),
    ("Headphones", 1, 2000)
]
def calculate_subtotal(cart):
    subtotals = []
    for item in cart:
        name, qty, price = item
        cost = qty * price
        subtotals.append((name, qty, price, cost))
    return subtotals
def calculate_total(subtotals):
    subtotal_amount = sum(item[3] for item in subtotals)
    if subtotal_amount > 3000:
        discount = 0.10 * subtotal_amount
    else:
        discount = 0
    gst = 0.05 * (subtotal_amount - discount)

    total_amount = subtotal_amount - discount + gst
    return subtotal_amount, discount, gst, total_amount
def display_bill(cart):
    subtotals = calculate_subtotal(cart)
    subtotal_amount, discount, gst, total_amount = calculate_total(subtotals)

    print("------ BILL DETAILS ------")
    for item in subtotals:
        name, qty, price, cost = item
        print(f"{name} (x{qty}) @ Rs.{price}/unit = Rs.{cost}")

    print("\n------ SUMMARY ------")
    print(f"Subtotal: Rs.{subtotal_amount:.2f}")
    print(f"Discount: Rs.{discount:.2f}")
    print(f"GST (5%): Rs.{gst:.2f}")
    print(f"Total Amount: Rs.{total_amount:.2f}")
display_bill(cart)
