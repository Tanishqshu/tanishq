from cafe_management_system.menu import Menu
from cafe_management_system.orders import OrderManager, OrderItem
import sys


ADMIN_PASS = "admin"


def print_menu(menu: Menu):
    items = menu.list_items()
    if not items:
        print("No menu items available.")
        return
    print("ID  Name                      Category     Price   Stock")
    print("--  ----                      --------     -----   -----")
    for it in items:
        print(f"{it.id:<3} {it.name:<25} {it.category:<12} {it.price:7.2f}  {it.stock}")


def take_order(menu: Menu, orders: OrderManager):
    print_menu(menu)
    cart = []
    while True:
        choice = input("Enter item ID to add (or 'done'): ").strip()
        if choice.lower() in ("done", "q", "quit"):
            break
        if not choice.isdigit():
            print("Please enter a numeric item ID.")
            continue
        item_id = int(choice)
        item = menu.get(item_id)
        if not item:
            print("Item id not found.")
            continue
        qty_s = input(f"Quantity for '{item.name}' (available {item.stock}): ").strip()
        if not qty_s.isdigit():
            print("Enter a numeric quantity.")
            continue
        qty = int(qty_s)
        if qty <= 0:
            print("Quantity must be positive.")
            continue
        if qty > item.stock:
            print("Not enough stock.")
            continue
        cart.append(OrderItem(item.id, item.name, item.price, qty))
        item.stock -= qty
        menu.save()
        print(f"Added {qty} x {item.name}")

    if not cart:
        print("No items in order.")
        return
    order = orders.place_order(cart)
    print("Order placed:")
    for i in order.items:
        print(f" - {i.qty} x {i.name} @ {i.price:.2f}")
    print(f"Total: {order.total:.2f}")


def admin_menu(menu: Menu):
    pw = input("Enter admin password: ")
    if pw != ADMIN_PASS:
        print("Wrong password.")
        return
    while True:
        print("Admin: 1)add menu item  2)remove item  3)restock  4)back")
        choice = input("Choice: ").strip()
        if choice == "1":
            name = input("Name: ")
            price = float(input("Price: "))
            cat = input("Category: ")
            stock = int(input("Initial stock: "))
            itm = menu.add_item(name, price, cat, stock)
            print(f"Added item {itm.id}: {itm.name}")
        elif choice == "2":
            iid = int(input("Item ID to remove: "))
            if menu.remove_item(iid):
                print("Removed.")
            else:
                print("Not found.")
        elif choice == "3":
            iid = int(input("Item ID to restock: "))
            delta = int(input("Add quantity: "))
            if menu.change_stock(iid, delta):
                print("Stock updated.")
            else:
                print("Not found.")
        elif choice == "4":
            break
        else:
            print("Unknown choice.")


def main():
    menu = Menu()
    orders = OrderManager()
    while True:
        print("\nCafe Management System")
        print("1) View Menu")
        print("2) Place Order")
        print("3) View Orders")
        print("4) Admin")
        print("5) Quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            print_menu(menu)
        elif choice == "2":
            take_order(menu, orders)
        elif choice == "3":
            ords = orders.list_orders()
            if not ords:
                print("No orders yet.")
            for o in ords:
                print(f"Order {o.id} at {o.timestamp} - Total {o.total:.2f}")
        elif choice == "4":
            admin_menu(menu)
        elif choice == "5":
            print("Bye")
            sys.exit(0)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
