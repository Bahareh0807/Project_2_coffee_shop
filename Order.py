from Menu import menu

orders = []

def add_order():
    product = input("Enter product name : ").strip().lower()

    if product not in menu:
        print("This product does not exist in this shop")
        return

    try:
        quantity = int(input("Product count : "))
        if quantity <= 0:
            print("The number must be more than 0 ")
            return
    except ValueError:
        print("Please enter an intiger number for product count : ")
        return

    orders.append({
        "product": product,
        "price": menu[product],
        "quantity": quantity
    })
    print("Your order registered successfully")

def show_orders():
    if not orders:
        print("No orders have been registered yet.")
        return

    print("\n========== Orders ==========")
    for order in orders:
        print(f"Product: {order['product']} | Price: {order['price']:,} Toman | Count: {order['quantity']}")
