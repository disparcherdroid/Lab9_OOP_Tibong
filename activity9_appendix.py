"""
Activity 9 - Object-Oriented Programming (OOP): Appendix E & F (Additional Exercises)
Student Name: Kylle C. Tibong
Section: BSECE-1C
Student ID: TUPM_26_1183
"""

# =========================================================================
# 1. Library Book Management System
# =========================================================================
class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available

    def status(self):
        return "Available" if self.available else "Borrowed"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author, available=True):
        self.books.append(Book(title, author, available))

    def find(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def borrow(self, title):
        book = self.find(title)
        if book is None:
            return f"Error: '{title}' does not exist in the library."
        if not book.available:
            return f"Error: '{book.title}' is already borrowed."
        book.available = False
        return f"Success: you borrowed '{book.title}'."

    def return_book(self, title):
        book = self.find(title)
        if book is None:
            return f"Error: '{title}' does not exist in the library."
        if book.available:
            return f"Error: '{book.title}' was not borrowed."
        book.available = True
        return f"Success: you returned '{book.title}'."

    def display(self):
        print(f"{'No.':<5}{'Title':<28}{'Author':<20}{'Status'}")
        for i, book in enumerate(self.books, 1):
            print(f"{i:<5}{book.title:<28}{book.author:<20}{book.status()}")


def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value and any(ch.isalpha() for ch in value):
            return value
        print("Invalid input. Enter text (not blank or only numbers).")


def read_int_min(prompt, minimum):
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Invalid input. Enter a whole number.")
            continue
        if number >= minimum:
            return number
        print(f"Enter a number that is at least {minimum}.")


def read_status(prompt):
    while True:
        value = input(prompt).strip().lower()
        if value in ("available", "a"):
            return True
        if value in ("borrowed", "b"):
            return False
        print("Invalid status. Type 'available' or 'borrowed'.")


def run_library():
    library = Library()
    count = read_int_min("How many books do you want to add? ", 1)
    for i in range(1, count + 1):
        print(f"Book {i}:")
        title = read_text(" Title: ")
        author = read_text(" Author: ")
        available = read_status(" Status (available/borrowed): ")
        library.add_book(title, author, available)

    while True:
        print("\n1. Borrow a book 2. Return a book 3. Display books 4. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            print(library.borrow(read_text("Title to borrow: ")))
        elif choice == "2":
            print(library.return_book(read_text("Title to return: ")))
        elif choice == "3":
            library.display()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, 3, or 4.")


# =========================================================================
# 2. Employee Payroll System
# =========================================================================
class Employee:
    REGULAR_HOURS = 160
    OVERTIME_RATE = 1.5

    def __init__(self, name, hourly_rate, hours):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours = hours

    def base_salary(self):
        return self.hourly_rate * min(self.hours, self.REGULAR_HOURS)

    def overtime_hours(self):
        return max(0, self.hours - self.REGULAR_HOURS)

    def overtime_pay(self):
        return self.overtime_hours() * self.hourly_rate * self.OVERTIME_RATE

    def total_salary(self):
        return self.base_salary() + self.overtime_pay()


def read_name(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Invalid input. Name cannot be blank.")


def read_count(prompt):
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Invalid input. Enter a whole number.")
            continue
        if number >= 1:
            return number
        print("You must enter at least one employee.")


def read_non_negative(prompt):
    while True:
        try:
            number = float(input(prompt))
        except ValueError:
            print("Invalid input. Enter a number.")
            continue
        if number >= 0:
            return number
        print("Negative values are not allowed.")


def run_payroll():
    count = read_count("Number of employees: ")
    employees = []
    for i in range(1, count + 1):
        print(f"Employee {i}:")
        name = read_name(" Name: ")
        rate = read_non_negative(" Hourly wage (P): ")
        hours = read_non_negative(" Total hours worked: ")
        employees.append(Employee(name, rate, hours))

    print("\n" + "=" * 68)
    print(f"{'Name':<12}{'Hours':>8}{'Base Salary':>16}{'Overtime Pay':>16}{'Total Salary':>16}")
    print("=" * 68)
    for e in employees:
        ot = f"P{e.overtime_pay():,.2f}" if e.overtime_hours() > 0 else "-"
        print(
            f"{e.name:<12}{e.hours:>8.1f}"
            f"{'P' + format(e.base_salary(), ',.2f'):>16}"
            f"{ot:>16}"
            f"{'P' + format(e.total_salary(), ',.2f'):>16}"
        )


# =========================================================================
# 3. Online Shopping Cart System
# =========================================================================
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


class ShoppingCart:
    def __init__(self):
        self.items = {}  # Product -> quantity in cart

    def add(self, product, quantity):
        in_cart = self.items.get(product, 0)
        if quantity <= 0:
            return "Error: quantity must be at least 1."
        if quantity > product.stock - in_cart:
            return f"Error: only {product.stock - in_cart} {product.name}(s) left in stock."
        self.items[product] = in_cart + quantity
        return f"Added {quantity} x {product.name} to the cart."

    def remove(self, product, quantity):
        in_cart = self.items.get(product, 0)
        if in_cart == 0:
            return f"Error: {product.name} is not in the cart."
        if quantity <= 0 or quantity > in_cart:
            return f"Error: enter a quantity from 1 to {in_cart}."
        if quantity == in_cart:
            del self.items[product]
        else:
            self.items[product] = in_cart - quantity
        return f"Removed {quantity} x {product.name} from the cart."

    def total(self):
        return sum(p.price * q for p, q in self.items.items())

    def show(self):
        if not self.items:
            print("Cart is empty.")
            return
        for p, q in self.items.items():
            print(f" {p.name:<12} {q} x P{p.price:>9,.2f} = P{p.price * q:>10,.2f}")
        print(f" {'TOTAL':<12} P{self.total():,.2f}")

    def checkout(self):
        for p, q in self.items.items():
            p.stock -= q
        self.items.clear()


def read_int(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        return None


def pick_product(products):
    number = read_int("Product number: ")
    if number is None or not 1 <= number <= len(products):
        print(f"Error: invalid selection. Choose 1 to {len(products)}.")
        return None
    return products[number - 1]


def run_shopping_cart():
    products = [
        Product("Laptop", 45000, 3),
        Product("Mouse", 500, 10),
        Product("Keyboard", 1500, 5),
        Product("Monitor", 8000, 2),
        Product("USB Cable", 150, 20),
    ]
    cart = ShoppingCart()
    while True:
        print("\n1. Show products 2. Add to cart 3. Remove from cart 4. View cart 5. Checkout")
        choice = input("Choose: ").strip()
        if choice == "1":
            for i, p in enumerate(products, 1):
                print(f" {i}. {p.name:<10} P{p.price:>9,.2f} stock: {p.stock}")
        elif choice == "2":
            product = pick_product(products)
            if product:
                quantity = read_int("Quantity: ")
                print(cart.add(product, quantity) if quantity is not None else "Error: enter a whole number.")
        elif choice == "3":
            product = pick_product(products)
            if product:
                quantity = read_int("Quantity to remove: ")
                print(cart.remove(product, quantity) if quantity is not None else "Error: enter a whole number.")
        elif choice == "4":
            cart.show()
        elif choice == "5":
            cart.show()
            cart.checkout()
            print("Checkout complete. Thank you for shopping!")
            break
        else:
            print("Invalid choice. Enter 1 to 5.")


if __name__ == "__main__":
    while True:
        print("\n=== Activity 9 Appendix Exercises ===")
        print("1. Library Book Management System")
        print("2. Employee Payroll System")
        print("3. Online Shopping Cart System")
        print("4. Exit")
        selection = input("Select exercise to run (1-4): ").strip()
        if selection == "1":
            run_library()
        elif selection == "2":
            run_payroll()
        elif selection == "3":
            run_shopping_cart()
        elif selection == "4":
            break
        else:
            print("Invalid selection.")
