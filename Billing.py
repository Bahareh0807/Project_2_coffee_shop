from Order import orders

def calculate_total():
    total = 0
    for order in orders:
        total += order["price"] * order["quantity"]
    return total

def calculate_discount(total):
    if total > 1000000:
        return total * 0.10
    return 0

def print_invoice():
    if not orders:
        print("To print your bill, first register an order.")
        return

    print("\n========== BILL ==========")
    for order in orders:
        subtotal = order["price"] * order["quantity"]
        print(f"{order['product']} | Count: {order['quantity']} | Price: {subtotal:,} Toman")

    total = calculate_total()
    discount = calculate_discount(total)
    final_amount = total - discount

    print("--------------------------------")
    print(f" Total price : {total:,.0f} Toman")
    print(f" Discount : {discount:,.0f} Toman")
    print(f" Final payable price : {final_amount:,.0f} Toman")
