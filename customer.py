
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


class CustomerSystem:
    def __init__(self):
        self.movies = [
            {"title": "Avengers: Endgame", "time": "7:00 PM"},
            {"title": "Inception", "time": "9:30 PM"},
            {"title": "Interstellar", "time": "11:45 PM"}
        ]
        self.customers = {}
        self.bookings = []

    def register_account(self):
        print("\n--- Register or Update Account ---")
        email = input("Enter your email: ")
        name = input("Enter your name: ")
        phone = input("Enter your phone number: ")

        self.customers[email] = {"name": name, "phone": phone}
        print(f"Account saved successfully for {name} ({email}).")

    def view_movies(self):
        print("\n--- Now Showing ---")
        for m in self.movies:
            print(f"Title: {m['title']} | Time: {m['time']}")

    def book_ticket(self):
        print("\n--- Book Ticket ---")
        email = input("Enter your registered email: ")
        if email not in self.customers:
            print("Account not found. Please register first.")
            return

        self.view_movies()
        movie = input("Enter movie title to book: ")
        seat = input("Enter seat number: ")

        self.bookings.append({"email": email, "movie": movie, "seat": seat})
        print(f"Booking confirmed for {movie} (Seat {seat}).")

    def cancel_booking(self):
        print("\n--- Cancel Booking ---")
        email = input("Enter your email: ")
        found = [b for b in self.bookings if b["email"] == email]

        if not found:
            print("No bookings found.")
            return

        for i, b in enumerate(found, 1):
            print(f"{i}. {b['movie']} - Seat {b['seat']}")

        cancel = int(input("Enter number to cancel: ")) - 1
        if 0 <= cancel < len(found):
            self.bookings.remove(found[cancel])
            print("Booking canceled successfully.")
        else:
            print("Invalid choice.")

    def view_booking_history(self):
        print("\n--- Booking History ---")
        email = input("Enter your email: ")
        found = [b for b in self.bookings if b["email"] == email]

        if not found:
            print("No booking history found.")
        else:
            for b in found:
                print(f"{b['movie']} (Seat {b['seat']})")

    def menu(self):
        while True:
            print("\n=== Customer Menu ===")
            print("1. Register or Update Account")
            print("2. View Movies")
            print("3. Book Ticket")
            print("4. Cancel Booking")
            print("5. View Booking History")
            print("6. Exit")

            choice = input("Enter your choice: ")
            if choice == "1":
                self.register_account()
            elif choice == "2":
                self.view_movies()
            elif choice == "3":
                self.book_ticket()
            elif choice == "4":
                self.cancel_booking()
            elif choice == "5":
                self.view_booking_history()
            elif choice == "6":
                print("Exiting Customer System.")
                break
            else:
                print("Invalid choice. Try again.")
if __name__ == "__main__":
    system = CustomerSystem()
    system.menu()
