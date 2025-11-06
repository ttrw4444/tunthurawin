import os

CUSTOMERS_FILE = "customers.txt"
MOVIES_FILE = "movies.txt"
SHOWTIMES_FILE = "showtimes.txt"
BOOKINGS_FILE = "bookings.txt"
TECHNICIAN_FILE = "technicians.txt"
CLERKS_FILE = "clerks.txt"
MANAGERS_FILE = "managers.txt"

# ---------------- FILE HANDLING ----------------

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

def ensure_files():
    for file in [CUSTOMERS_FILE, MOVIES_FILE, SHOWTIMES_FILE, BOOKINGS_FILE, TECHNICIAN_FILE, CLERKS_FILE, MANAGERS_FILE]:
        if not os.path.exists(file):
            open(file, "w").close()

# ---------------- ID GENERATION ----------------

def generate_id(prefix, existing):
    if not existing:
        return prefix + "001"
    last_id = existing[-1][0]
    number = int(last_id[1:]) + 1
    return f"{prefix}{number:03d}"

# ---------------- INITIAL DATA ----------------

def initialize_movies():
    movies = load_file(MOVIES_FILE)
    if not movies:
        default_movies = [
            ["M001", "Interstellar", "Now Showing", "30.00", "50"],
            ["M002", "The Conjuring", "Now Showing", "30.00", "40"],
            ["M003", "Five Nights at Freddy's", "Now Showing", "28.00", "30"],
            ["M004", "21 Jump Street", "Now Showing", "15.00", "45"],
            ["M005", "Shawshank Redemption", "Now Showing", "31.00", "40"]
        ]
        save_file(MOVIES_FILE, default_movies)
        print("🎬 Default movie list initialized.")

def initialize_showtimes():
    showtimes = load_file(SHOWTIMES_FILE)
    if not showtimes:
        default_showtimes = [
            ["S001", "M001", "12:00 PM", "50"],
            ["S002", "M001", "7:00 PM", "50"],
            ["S003", "M002", "3:00 PM", "40"],
            ["S004", "M003", "5:30 PM", "30"],
            ["S005", "M004", "9:00 PM", "45"],
            ["S006", "M005", "10:30 AM", "40"]
        ]
        save_file(SHOWTIMES_FILE, default_showtimes)
        print("🕒 Default showtimes initialized.")

# ---------------- CUSTOMER FUNCTIONS ----------------

def register_account():
    customers = load_file(CUSTOMERS_FILE)
    name = input("Enter Name: ").strip()
    email = input("Enter Email: ").strip()
    phone = input("Enter Contact Number: ").strip()

    if not name or not email or not phone:
        print("❌ Invalid input, all fields required.")
        return

    for c in customers:
        if c[1] == email or c[2] == phone:
            print("⚠️ Account already exists, try again.")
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
                print("❌ Invalid choice.")
                return
            save_file(CUSTOMERS_FILE, customers)
            print("✅ Account updated successfully!")
            return
    print("❌ Customer ID not found.")

# ---------------- MOVIE & BOOKING ----------------

def view_movies():
    movies = load_file(MOVIES_FILE)
    if not movies:
        print("No movies found.")
        return
    print("\n--- 🎥 Now Showing ---")
    print("ID | Title | Status | Price | Seats")
    for m in movies:
        print(" | ".join(m))

def view_showtimes():
    showtimes = load_file(SHOWTIMES_FILE)
    movies = {m[0]: m[1] for m in load_file(MOVIES_FILE)}

    if not showtimes:
        print("No showtimes available.")
        return
    print("\n--- 🕒 Movie Showtimes ---")
    print("ShowID | Movie | Time | Seats Available")
    for s in showtimes:
        movie_title = movies.get(s[1], "Unknown Movie")
        print(f"{s[0]} | {movie_title} | {s[2]} | {s[3]}")

def book_tickets():
    customers = load_file(CUSTOMERS_FILE)
    showtimes = load_file(SHOWTIMES_FILE)
    bookings = load_file(BOOKINGS_FILE)

    cid = input("Enter your Customer ID: ").strip()
    if not any(c[0] == cid for c in customers):
        print("❌ Invalid Customer ID.")
        return

    view_showtimes()
    sid = input("Enter Showtime ID to book: ").strip()
    selected = next((s for s in showtimes if s[0] == sid), None)

    if not selected:
        print("❌ Showtime not found.")
        return

    if int(selected[3]) <= 0:
        print("❌ No seats available.")
        return

    seat = input("Enter seat number (e.g., A1): ").strip().upper()
    bid = generate_id("B", bookings)
    bookings.append([bid, cid, selected[1], sid, seat, "Booked"])
    selected[3] = str(int(selected[3]) - 1)

    save_file(BOOKINGS_FILE, bookings)
    save_file(SHOWTIMES_FILE, showtimes)
    print(f"✅ Booking successful! Booking ID: {bid}")

def cancel_booking():
    bookings = load_file(BOOKINGS_FILE)
    cid = input("Enter Customer ID: ").strip()
    bid = input("Enter Booking ID: ").strip()

    for b in bookings:
        if b[0] == bid and b[1] == cid and b[5] == "Booked":
            b[5] = "Cancelled"
            save_file(BOOKINGS_FILE, bookings)
            print("✅ Booking cancelled successfully.")
            return
    print("❌ Booking not found or already cancelled.")

def view_booking_history():
    bookings = load_file(BOOKINGS_FILE)
    cid = input("Enter Customer ID: ").strip()
    found = [b for b in bookings if b[1] == cid]
    if not found:
        print("No bookings found for this Customer ID.")
        return
    print("\n--- 🎫 Booking History ---")
    print("BookingID | MovieID | ShowtimeID | Seat | Status")
    for b in found:
        print(" | ".join(b))

# ---------------- MENUS ----------------

def main_menu():
    while True:
        print("\n====== 🎬 Movie Ticketing System ======")
        print("1. Register Account")
        print("2. Update Account")
        print("3. View Movies")
        print("4. View Showtimes")
        print("5. Book Tickets")
        print("6. Cancel Booking")
        print("7. View Booking History")
        print("8. Exit")

        choice = input("Enter choice: ").strip()
        if choice == "1":
            register_account()
        elif choice == "2":
            update_account()
        elif choice == "3":
            view_movies()
        elif choice == "4":
            view_showtimes()
        elif choice == "5":
            book_tickets()
        elif choice == "6":
            cancel_booking()
        elif choice == "7":
            view_booking_history()
        elif choice == "8":
            print("❤️ Thank you for using our system. See you again!")
            break
        else:
            print("❌ Invalid option. Try again.")

# ---------------- RUN ----------------

if __name__ == "__main__":
    ensure_files()
    initialize_movies()
    initialize_showtimes()
    main_menu()
