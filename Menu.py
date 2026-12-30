menu = {
    "americano": 200,
    "latte": 260,
    "mocha": 290,
    "espresso": 190,
    "black tea": 170,
    "green tea": 200,
    "walnut and carrot cake": 280,
    "strawberry tart": 50,
    "croissant": 230,
    "san sebastian": 320,
    "cookie": 180
}
def show_menu():
    print("\n========== Cafe Menu ==========")
    for product, price in menu.items():
        print(f"{product}: {price:,} Toman")
