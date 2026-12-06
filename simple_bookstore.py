# Online Bookstore Management System - simple console version
# Run:  python simple_bookstore.py

DELIVERY_CHARGE = 50

# ---------------- Data (stored in simple lists / dictionaries) ----------------
users = [
    {"username": "admin",   "password": "admin123", "role": "admin"},
    {"username": "manager", "password": "mgr123",   "role": "manager"},
]
books = [
    {"id": 1, "title": "Software Engineering", "author": "Pressman", "category": "Technology", "price": 500, "stock": 10},
    {"id": 2, "title": "Python Basics",        "author": "Guido",    "category": "Technology", "price": 300, "stock": 5},
]
cart = []      # items: {"book_id": 1, "quantity": 2}
orders = []    # items: {"id": 1, "customer": "abc", "items": [...], "total": 1050, "status": "Order Confirmed"}


# ---------------- 1. Login & Authentication ----------------
def register():
    username = input("Choose username: ")
    for u in users:
        if u["username"] == username:
            print("Username already taken")
            return
    password = input("Choose password: ")
    users.append({"username": username, "password": password, "role": "customer"})
    print("Registered successfully")


def login():
    username = input("Username: ")
    password = input("Password: ")
    for u in users:
        if u["username"] == username and u["password"] == password:
            print("Login successful")
            return u
    print("Invalid username or password")
    return None


# ---------------- 2. Book & Category Management ----------------
def find_book(book_id):
    for b in books:
        if b["id"] == book_id:
            return b
    return None


def show_books(list_of_books):
    if not list_of_books:
        print("No books found")
    for b in list_of_books:
        print(b["id"], "|", b["title"], "|", b["author"], "|", b["category"],
              "| Rs.", b["price"], "| Stock:", b["stock"])


def search_books():
    word = input("Search by title / author / category: ").lower()
    result = [b for b in books
              if word in b["title"].lower() or word in b["author"].lower() or word in b["category"].lower()]
    show_books(result)


def add_book():
    new_id = len(books) + 1
    title = input("Title: ")
    author = input("Author: ")
    category = input("Category: ")
    price = int(input("Price: "))
    stock = int(input("Stock: "))
    books.append({"id": new_id, "title": title, "author": author,
                  "category": category, "price": price, "stock": stock})
    print("Book added")


def remove_book():
    book = find_book(int(input("Book id to remove: ")))
    if book:
        books.remove(book)
        print("Book removed")
    else:
        print("Book not found")


# ---------------- 3. Inventory Management ----------------
def update_stock():
    book = find_book(int(input("Book id: ")))
    if book:
        book["stock"] = int(input("New stock: "))
        print("Stock updated")
    else:
        print("Book not found")


# ---------------- 4. Shopping Cart ----------------
def add_to_cart():
    book = find_book(int(input("Book id: ")))
    if not book:
        print("Book not found")
        return
    qty = int(input("Quantity: "))
    if qty < 1 or qty > book["stock"]:
        print("Quantity not available")
        return
    cart.append({"book_id": book["id"], "quantity": qty})
    print("Book added to cart")


def update_cart():
    book_id = int(input("Book id in cart: "))
    for item in cart:
        if item["book_id"] == book_id:
            item["quantity"] = int(input("New quantity: "))
            print("Cart updated")
            return
    print("Book not in cart")


def view_cart():
    if not cart:
        print("Cart is empty")
    for item in cart:
        book = find_book(item["book_id"])
        print(book["title"], "x", item["quantity"], "= Rs.", book["price"] * item["quantity"])


# ---------------- 5. Order Amount Calculation ----------------
def calculate_total(price, quantity):
    # Order Total = (Book Price x Quantity) + Delivery Charge
    return price * quantity + DELIVERY_CHARGE


def cart_total():
    subtotal = 0
    for item in cart:
        book = find_book(item["book_id"])
        subtotal += book["price"] * item["quantity"]
    return subtotal + DELIVERY_CHARGE


# ---------------- 6. Payment ----------------
def make_payment(amount):
    print("Amount to pay: Rs.", amount)
    choice = input("Pay now? (yes/no): ").lower()
    if choice == "yes":
        print("Payment successful")
        return True
    print("Payment failed")
    return False


# ---------------- 7. Order Management ----------------
def place_order(customer):
    if not cart:
        print("Cart is empty")
        return
    total = cart_total()
    if not make_payment(total):
        return
    for item in cart:                              # reduce stock
        find_book(item["book_id"])["stock"] -= item["quantity"]
    order = {"id": len(orders) + 1, "customer": customer, "items": list(cart),
             "total": total, "status": "Order Confirmed"}
    orders.append(order)
    cart.clear()
    print("Order placed successfully. Order id:", order["id"], "| Total: Rs.", total)


def track_order(customer):
    order_id = int(input("Order id: "))
    for o in orders:
        if o["id"] == order_id and o["customer"] == customer:
            print("Order", o["id"], "| Total: Rs.", o["total"], "| Status:", o["status"])
            return
    print("Order not found")


def view_orders():
    for o in orders:
        print("Order", o["id"], "|", o["customer"], "| Rs.", o["total"], "|", o["status"])
    if not orders:
        print("No orders yet")


def process_order():
    order_id = int(input("Order id: "))
    for o in orders:
        if o["id"] == order_id:
            o["status"] = input("New status (Processing/Shipped/Delivered): ")
            print("Order updated")
            return
    print("Order not found")


# ---------------- 8. Report Generation ----------------
def sales_report():
    total_sales = sum(o["total"] for o in orders)
    print("Total orders:", len(orders))
    print("Total sales: Rs.", total_sales)


def inventory_report():
    print("Low stock books (less than 5):")
    show_books([b for b in books if b["stock"] < 5])


# ---------------- Menus (role based access) ----------------
def customer_menu(user):
    while True:
        print("\n1.Show books 2.Search 3.Add to cart 4.Update cart 5.View cart 6.Place order 7.Track order 0.Logout")
        c = input("Choice: ")
        if c == "1": show_books(books)
        elif c == "2": search_books()
        elif c == "3": add_to_cart()
        elif c == "4": update_cart()
        elif c == "5": view_cart()
        elif c == "6": place_order(user["username"])
        elif c == "7": track_order(user["username"])
        elif c == "0": break


def manager_menu():
    while True:
        print("\n1.Show books 2.Add book 3.Remove book 4.Update stock 5.View orders 6.Process order 0.Logout")
        c = input("Choice: ")
        if c == "1": show_books(books)
        elif c == "2": add_book()
        elif c == "3": remove_book()
        elif c == "4": update_stock()
        elif c == "5": view_orders()
        elif c == "6": process_order()
        elif c == "0": break


def admin_menu():
    while True:
        print("\n1.Sales report 2.Inventory report 3.View orders 4.Show books 0.Logout")
        c = input("Choice: ")
        if c == "1": sales_report()
        elif c == "2": inventory_report()
        elif c == "3": view_orders()
        elif c == "4": show_books(books)
        elif c == "0": break


def main():
    while True:
        print("\n===== ONLINE BOOKSTORE =====")
        print("1.Register  2.Login  0.Exit")
        c = input("Choice: ")
        if c == "1":
            register()
        elif c == "2":
            user = login()
            if user is None:
                continue
            if user["role"] == "customer": customer_menu(user)
            elif user["role"] == "manager": manager_menu()
            else: admin_menu()
        elif c == "0":
            break


if __name__ == "__main__":
    main()
