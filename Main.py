from Menu import show_menu
from Order import add_order, show_orders
from Billing import calculate_total, print_invoice
def main():
    while True:
        print("\n========== Coffee Shop ==========")
        print("1. View Cafe Menu ")
        print("2. Register Order")
        print("3. View order")
        print("4. Calculate order price")
        print("5. Print bill ")
        print("6. Exit")
        choice = input(" Your choice : ").strip()
        if choice == "1":
            show_menu()
        elif choice == "2":
            add_order()
        elif choice == "3":
            show_orders()
        elif choice == "4":
            print(f" Your total price : {calculate_total():,.0f} Toman")
        elif choice == "5":
            print_invoice()
        elif choice == "6":
            print(" SEE YOU NEXT TIME! ")
            break
        else:
            print(" Invalid number. Enter a number between 1 and 6. ")
if __name__ == "__main__":
    main()