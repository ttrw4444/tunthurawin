import os
import ast

# =============================================
# CINEMA MANAGEMENT SYSTEM
# =============================================

# =============================================
# CUSTOMER ROLE FUNCTIONALITY
# =============================================

# File paths
CUSTOMERS_FILE = "customers.txt"
BOOKINGS_FILE = "bookings.txt"
MOVIES_FILE = "movies.txt"

# Customer data storage
customers = []
bookings = []
movies = []


# ---------------- FILE HANDLING FUNCTIONS ----------------
def load_file(filename):
    """Load list data from a text file."""
    data = []
    if os.path.exists(filename):
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        data.append(ast.literal_eval(line))
                    except Exception:
                        pass
    return data


def save_file(filename, data):
    """Save list data to a text file."""
    with open(filename, "w") as f:
        for record in data:
            f.write(str(record) + "\n")


# Load existing data
customers = load_file(CUSTOMERS_FILE)
bookings = load_file(BOOKINGS_FILE)
movies = load_file(MOVIES_FILE)


def customer_register():
    """Register and update personal account details"""
    print("\n--- CUSTOMER REGISTRATION ---")
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    phone = input("Enter your phone number: ")
    password = input("Create a password: ")

    customer_id = len(customers) + 1
    customer = {
        'id': customer_id,
        'name': name,
        'email': email,
        'phone': phone,
        'password': password
    }
    customers.append(customer)
    save_file(CUSTOMERS_FILE, customers)
    print(f"Registration successful! Your customer ID is: {customer_id}")
    return customer_id


def customer_update_details(customer_id):
    """Update personal account details"""
    print("\n--- UPDATE CUSTOMER DETAILS ---")
    for customer in customers:
        if customer['id'] == customer_id:
            print(f"Current details: {customer}")
            customer['name'] = input("Enter new name (press enter to keep current): ") or customer['name']
            customer['email'] = input("Enter new email (press enter to keep current): ") or customer['email']
            customer['phone'] = input("Enter new phone (press enter to keep current): ") or customer['phone']
            save_file(CUSTOMERS_FILE, customers)
            print("Details updated successfully!")
            return
    print("Customer not found!")


def view_movies():
    """View currently showing and upcoming movies"""
    print("\n--- MOVIES LIST ---")
    if not movies:
        print("No movies available at the moment.")
        return

    for movie in movies:
        status = "Currently Showing" if movie['showing'] else "Upcoming"
        print(f"ID: {movie['id']} | {movie['title']} | {movie['genre']} | {status}")


def customer_book_ticket(customer_id):
    """Book tickets for available shows"""
    print("\n--- BOOK TICKETS ---")
    view_movies()

    if not movies:
        return

    movie_id = int(input("Enter movie ID: "))
    selected_movie = None
    for movie in movies:
        if movie['id'] == movie_id and movie['showing']:
            selected_movie = movie
            break

    if not selected_movie:
        print("Movie not available for booking!")
        return

    # Simulate seat selection
    print(f"Available seats for {selected_movie['title']}: A1, A2, A3, B1, B2, B3")
    seat = input("Enter seat number: ")

    booking_id = len(bookings) + 1
    booking = {
        'booking_id': booking_id,
        'customer_id': customer_id,
        'movie_id': movie_id,
        'movie_title': selected_movie['title'],
        'seat': seat,
        'status': 'confirmed'
    }
    bookings.append(booking)
    save_file(BOOKINGS_FILE, bookings)
    print(f"Booking confirmed! Booking ID: {booking_id}")


def customer_cancel_ticket(customer_id):
    """Cancel tickets"""
    print("\n--- CANCEL TICKETS ---")
    customer_bookings = [b for b in bookings if b['customer_id'] == customer_id and b['status'] == 'confirmed']

    if not customer_bookings:
        print("No active bookings found!")
        return

    for booking in customer_bookings:
        print(f"Booking ID: {booking['booking_id']} | Movie: {booking['movie_title']} | Seat: {booking['seat']}")

    booking_id = int(input("Enter booking ID to cancel: "))
    for booking in bookings:
        if booking['booking_id'] == booking_id and booking['customer_id'] == customer_id:
            booking['status'] = 'cancelled'
            save_file(BOOKINGS_FILE, bookings)
            print("Booking cancelled successfully!")
            return
    print("Booking not found!")


def view_booking_history(customer_id):
    """Access booking history and seat information"""
    print("\n--- BOOKING HISTORY ---")
    customer_bookings = [b for b in bookings if b['customer_id'] == customer_id]

    if not customer_bookings:
        print("No booking history found!")
        return

    for booking in customer_bookings:
        status = booking['status']
        print(
            f"Booking ID: {booking['booking_id']} | Movie: {booking['movie_title']} | Seat: {booking['seat']} | Status: {status}")


# =============================================
# TECHNICIAN ROLE FUNCTIONALITY
# =============================================

screening_schedules = []
technical_issues = []
equipment_status = []


def view_screening_schedules():
    """View upcoming movie screening schedules"""
    print("\n--- SCREENING SCHEDULES ---")
    if not screening_schedules:
        print("No screening schedules available.")
        return

    for schedule in screening_schedules:
        print(f"Movie: {schedule['movie']} | Auditorium: {schedule['auditorium']} | Time: {schedule['time']}")


# (Technician, Clerk, and Manager sections stay the same — unchanged)

# =============================================
# MAIN SYSTEM INTERFACE
# =============================================

def main():
    """Main system interface"""
    print("=== CINEMA MANAGEMENT SYSTEM ===")

    # Add 5 movies if file is empty
    if not movies:
        sample_movies = [
            {'id': 1, 'title': 'The Flash', 'genre': 'Action', 'duration': '120 min', 'showing': True},
            {'id': 2, 'title': 'Barbie', 'genre': 'Comedy', 'duration': '115 min', 'showing': True},
            {'id': 3, 'title': 'Avatar 2', 'genre': 'Adventure', 'duration': '180 min', 'showing': True},
            {'id': 4, 'title': 'Oppenheimer', 'genre': 'Drama', 'duration': '170 min', 'showing': True},
            {'id': 5, 'title': 'Frozen 3', 'genre': 'Animation', 'duration': '110 min', 'showing': False}
        ]
        movies.extend(sample_movies)
        save_file(MOVIES_FILE, movies)

    # Original menu unchanged
    while True:
        print("\n=== MAIN MENU ===")
        print("1. Customer")
        print("2. Technician")
        print("3. Ticketing Clerk")
        print("4. Cinema Manager")
        print("5. Exit")

        role_choice = input("Select your role: ")

        if role_choice == "1":
            print("\n=== CUSTOMER PORTAL ===")
            print("1. Register")
            print("2. Update Details")
            print("3. View Movies")
            print("4. Book Ticket")
            print("5. Cancel Ticket")
            print("6. View Booking History")

            choice = input("Select option: ")
            if choice == "1":
                customer_register()
            elif choice == "2":
                customer_id = int(input("Enter your customer ID: "))
                customer_update_details(customer_id)
            elif choice == "3":
                view_movies()
            elif choice == "4":
                customer_id = int(input("Enter your customer ID: "))
                customer_book_ticket(customer_id)
            elif choice == "5":
                customer_id = int(input("Enter your customer ID: "))
                customer_cancel_ticket(customer_id)
            elif choice == "6":
                customer_id = int(input("Enter your customer ID: "))
                view_booking_history(customer_id)

        elif role_choice == "5":
            print("Thank you for using Cinema Management System!")
            break


# Run the system
if __name__ == "__main__":
    main()
