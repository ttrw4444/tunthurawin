CUSTOMERS_FILE = "customers.txt"
MOVIES_FILE = "movies.txt"
SHOWTIMES_FILE = "showtimes.txt"
BOOKINGS_FILE = "bookings.txt"

def load_file(filename):
    data = []
    try:
        with open(filename, "r") as f:
            for line in f:
                if line.strip():
                    data.append(line.strip().split(","))
    except FileNotFoundError:
        pass
    return data

def save_file(filename, data):
    with open(filename, "w") as f:
        for row in data:
            f.write(",".join(row) + "\n")


def generate_id(prefix, existing):
    if not existing:
        return prefix + "001"
    last_id = existing[-1][0]
    number = int(last_id[1:]) + 1
    return f"{prefix}{number:03d}"



def register_account():
    customers = load_file(CUSTOMERS_FILE)
    name = input("Enter Name: ").strip()
    email = input("Enter Email: ").strip()
    phone = input("Enter Contact Number: ").strip()

    if not name or not email or not phone:
        print(" Invalid input, all fields required.")
        return

    for c in customers:
        if c[1] == email or c[2] == phone:
            print("Account already exists, try again.")
            return

    cid = generate_id("C", customers)
    customers.append([cid, email, phone, name])
    save_file(CUSTOMERS_FILE, customers)
    print(f"✅ Account created successfully! Your Customer ID: {cid}")


def update_account():
    customers = load_file(CUSTOMERS_FILE)
    cid = input("Enter Customer ID: ").strip()
    for c in customers:
        if c[0] == cid:
            print("1. Update Name\n2. Update Email\n3. Update Phone")
            choice = input("Enter choice: ")
            new_value = input("Enter new value: ")
            if choice == "1":
                c[3] = new_value
            elif choice == "2":
                c[1] = new_value
            elif choice == "3":
                c[2] = new_value
            else:
                print(" Invalid choice.")
                return
            save_file(CUSTOMERS_FILE, customers)
            print("✅ Account updated successfully!")
            return
    print(" Customer ID not found.")




def view_movies():

    popular_movies = [
        ["M001", "Intersteller", "Now Showing", "30.00", "50"],
        ["M002", "The Conjuring", "Now Showing", "30.00", "40"],
        ["M003", "Five night at Freedy", "Now Showing", "28.00", "30"],
        ["M004", "21 jump street", "Now Showing", "15.00", "45"],
        ["M005", "Shaw Shank", "Now Showing", "31.00", "40"]
    ]

    print("\n--- Top 5 Popular Movies ---")
    print("ID | Title | Status | Price | Seats Available")
    for m in popular_movies:
        print(" | ".join(m))


def book_tickets():

    popular_movies = [
        ["M001", "Intersteller", "Now Showing", "30.00", "50"],
        ["M002", "The Conjuring", "Now Showing", "30.00", "40"],
        ["M003", "Five night at Freedy", "Now Showing", "28.00", "30"],
        ["M004", "21 jump street", "Now Showing", "15.00", "45"],
        ["M005", "Shaw Shank", "Now Showing", "31.00", "40"]
    ]
    customers = load_file(CUSTOMERS_FILE)
    cid = input("Enter your Customer ID: ").strip()

    if not any(c[0] == cid for c in customers):
        print(" Invalid Customer ID,Please try again.")
        return

    print("\n--- Available Movies ---")
    for m in popular_movies:
        print(f"ID: {m[0]} | Title: {m[1]} | Price: ${m[3]} | Seats Available: {m[4]}")

    mid = input("Enter Movie ID: ").strip()

    selected_movie = next((m for m in popular_movies if m[0] == mid), None)
    if not selected_movie:
        print(" Movie not found.")
        return
    print(f"\nYou selected: {selected_movie[1]} - Price: ${selected_movie[3]}")

    available_seats = [f"{chr(65 + i)}{j + 1}" for i in range(5) for j in range(5)]  # A1, A2, ..., E5
    print(f"\nAvailable seats: {', '.join(available_seats)}")

    seat = input("Enter your seat choice (e.g., A1): ").strip().upper()

    if seat not in available_seats:
        print("Seat not available. Please Try another seat.")
        return

    bookings = load_file(BOOKINGS_FILE)

    for b in bookings:
        if b[2] == mid and seat in b[3].split(";"):
            print("Seat has already booked.")
            return

    bid = generate_id("B", bookings)
    bookings.append([bid, cid, mid, seat, "Booked"])
    save_file(BOOKINGS_FILE, bookings)
    print(f"✅ Booking successful! Booking ID: {bid}")


def cancel_booking():
    bookings = load_file(BOOKINGS_FILE)
    cid = input("Enter Customer ID: ").strip()
    bid = input("Enter Booking ID: ").strip()
    for b in bookings:
        if b[0] == bid and b[1] == cid and b[4] == "Booked":
            b[4] = "Cancelled"
            save_file(BOOKINGS_FILE, bookings)
            print("✅ Booking cancelled successfully.")
            return
    print(" Booking not found or already cancelled.")


def view_booking_history():
    bookings = load_file(BOOKINGS_FILE)
    cid = input("Enter Customer ID: ").strip()
    found = [b for b in bookings if b[1] == cid]
    if not found:
        print(" No bookings found for this Customer ID.")
        return
    print("\n--- Booking History ---")
    print("ID | Customer | Showtime | Seat | Status")
    for b in found:
        print(" | ".join(b))

def main_menu():
    while True:
        print("\n====== Movie Ticketing System ======")
        print("1. Register Account")
        print("2. Update Account")
        print("3. View Movies")
        print("4. Book Tickets")
        print("5. Cancel Booking")
        print("6. View Booking History")
        print("7. Exit")

        choice = input("Enter choice: ").strip()
        if choice == "1":
            register_account()
        elif choice == "2":
            update_account()
        elif choice == "3":
            view_movies()
        elif choice == "4":
            book_tickets()
        elif choice == "5":
            cancel_booking()
        elif choice == "6":
            view_booking_history()
        elif choice == "7":
            print("Thank you for using our system❤️. See you again😇!")
            break
        else:
            print("Invalid option. Try again.")

main_menu()