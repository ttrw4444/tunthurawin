# =============================================
# CINEMA MANAGEMENT SYSTEM
# =============================================

# =============================================
# CUSTOMER ROLE FUNCTIONALITY
# =============================================

# Customer data storage
customers = []
bookings = []
movies = []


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

# Technician data storage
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


def report_technical_issue():
    """Report technical issues by auditorium"""
    print("\n--- REPORT TECHNICAL ISSUE ---")
    view_screening_schedules()

    auditorium = input("Enter auditorium number: ")
    issue_type = input("Enter issue type (projector/sound/air conditioner): ")
    description = input("Describe the issue: ")

    issue_id = len(technical_issues) + 1
    issue = {
        'issue_id': issue_id,
        'auditorium': auditorium,
        'issue_type': issue_type,
        'description': description,
        'status': 'reported'
    }
    technical_issues.append(issue)
    print(f"Technical issue reported! Issue ID: {issue_id}")


def confirm_equipment_readiness():
    """Confirm readiness of screening equipment"""
    print("\n--- EQUIPMENT READINESS CONFIRMATION ---")
    auditorium = input("Enter auditorium number: ")

    # Update equipment status
    for equipment in equipment_status:
        if equipment['auditorium'] == auditorium:
            equipment['status'] = 'ready'
            equipment['last_check'] = 'Current datetime'
            print(f"Auditorium {auditorium} equipment confirmed ready!")
            return

    # If not found, add new entry
    equipment = {
        'auditorium': auditorium,
        'status': 'ready',
        'last_check': 'Current datetime'
    }
    equipment_status.append(equipment)
    print(f"Auditorium {auditorium} equipment confirmed ready!")


def mark_equipment_maintenance():
    """Mark equipment as under maintenance or resolved"""
    print("\n--- EQUIPMENT MAINTENANCE STATUS ---")

    # Show current issues
    active_issues = [issue for issue in technical_issues if issue['status'] == 'reported']
    if active_issues:
        print("Active technical issues:")
        for issue in active_issues:
            print(f"Issue ID: {issue['issue_id']} | Auditorium: {issue['auditorium']} | Type: {issue['issue_type']}")

    action = input("Enter action (mark/maintenance or mark/resolved): ")

    if action == "mark/maintenance":
        auditorium = input("Enter auditorium number to mark under maintenance: ")
        for equipment in equipment_status:
            if equipment['auditorium'] == auditorium:
                equipment['status'] = 'under maintenance'
                print(f"Auditorium {auditorium} marked as under maintenance!")
                return
        print("Auditorium not found!")

    elif action == "mark/resolved":
        if active_issues:
            issue_id = int(input("Enter issue ID to mark as resolved: "))
            for issue in technical_issues:
                if issue['issue_id'] == issue_id:
                    issue['status'] = 'resolved'
                    print(f"Issue {issue_id} marked as resolved!")
                    return
            print("Issue ID not found!")
        else:
            print("No active issues to resolve!")


# =============================================
# TICKETING CLERK ROLE FUNCTIONALITY
# =============================================

def book_tickets_walkin():
    """Book tickets for walk-in customers"""
    print("\n--- WALK-IN TICKET BOOKING ---")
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
        print("Movie not available!")
        return

    # Get customer name for walk-in
    customer_name = input("Enter customer name: ")

    # Simulate seat selection and availability
    print(f"Available seats for {selected_movie['title']}: A1, A2, A3, B1, B2, B3")
    seat = input("Enter seat number: ")

    booking_id = len(bookings) + 1
    booking = {
        'booking_id': booking_id,
        'customer_name': customer_name,
        'movie_id': movie_id,
        'movie_title': selected_movie['title'],
        'seat': seat,
        'status': 'confirmed',
        'type': 'walk-in'
    }
    bookings.append(booking)

    # Process payment
    amount = 15.00  # Standard ticket price
    print(f"Amount due: ${amount}")
    payment = input("Process payment (cash/card): ")

    print(f"Booking confirmed! Booking ID: {booking_id}")
    print(f"Receipt generated for {customer_name} - ${amount} paid via {payment}")


def cancel_modify_booking():
    """Cancel or modify existing bookings"""
    print("\n--- CANCEL/MODIFY BOOKING ---")

    # Find booking by ID or customer name
    search_type = input("Search by (1) Booking ID or (2) Customer Name: ")

    if search_type == "1":
        booking_id = int(input("Enter booking ID: "))
        target_bookings = [b for b in bookings if b['booking_id'] == booking_id]
    else:
        customer_name = input("Enter customer name: ")
        target_bookings = [b for b in bookings if
                           b.get('customer_name') == customer_name or b.get('customer_id') and any(
                               c['id'] == b['customer_id'] and c['name'] == customer_name for c in customers)]

    if not target_bookings:
        print("No bookings found!")
        return

    for booking in target_bookings:
        print(
            f"Booking ID: {booking['booking_id']} | Movie: {booking['movie_title']} | Seat: {booking['seat']} | Status: {booking['status']}")

    action = input("Enter action (cancel/modify): ")

    if action == "cancel":
        booking_id = int(input("Enter booking ID to cancel: "))
        for booking in bookings:
            if booking['booking_id'] == booking_id:
                booking['status'] = 'cancelled'
                print("Booking cancelled successfully!")
                return
        print("Booking not found!")

    elif action == "modify":
        booking_id = int(input("Enter booking ID to modify: "))
        for booking in bookings:
            if booking['booking_id'] == booking_id:
                print(f"Current seat: {booking['seat']}")
                new_seat = input("Enter new seat number: ")
                booking['seat'] = new_seat
                print("Booking modified successfully!")
                return
        print("Booking not found!")


def view_seating_availability():
    """View seating availability and screening details"""
    print("\n--- SEATING AVAILABILITY ---")
    view_movies()

    if not movies:
        return

    movie_id = int(input("Enter movie ID to check availability: "))

    # Simulate seat availability
    all_seats = ['A1', 'A2', 'A3', 'B1', 'B2', 'B3', 'C1', 'C2', 'C3']
    booked_seats = [b['seat'] for b in bookings if b['movie_id'] == movie_id and b['status'] == 'confirmed']
    available_seats = [seat for seat in all_seats if seat not in booked_seats]

    print(f"Booked seats: {booked_seats}")
    print(f"Available seats: {available_seats}")


# =============================================
# CINEMA MANAGER ROLE FUNCTIONALITY
# =============================================

def manage_movies():
    """Add, update, or remove movie listings"""
    print("\n--- MANAGE MOVIES ---")
    action = input("Enter action (add/update/remove/list): ")

    if action == "add":
        movie_id = len(movies) + 1
        title = input("Enter movie title: ")
        genre = input("Enter genre: ")
        duration = input("Enter duration: ")
        showing = input("Is it currently showing? (yes/no): ").lower() == 'yes'

        movie = {
            'id': movie_id,
            'title': title,
            'genre': genre,
            'duration': duration,
            'showing': showing
        }
        movies.append(movie)
        print(f"Movie '{title}' added successfully!")

    elif action == "update":
        view_movies()
        movie_id = int(input("Enter movie ID to update: "))
        for movie in movies:
            if movie['id'] == movie_id:
                movie['title'] = input("Enter new title (press enter to keep current): ") or movie['title']
                movie['genre'] = input("Enter new genre (press enter to keep current): ") or movie['genre']
                movie['duration'] = input("Enter new duration (press enter to keep current): ") or movie['duration']
                showing_input = input("Currently showing? (yes/no, press enter to keep current): ")
                if showing_input:
                    movie['showing'] = showing_input.lower() == 'yes'
                print("Movie updated successfully!")
                return
        print("Movie not found!")

    elif action == "remove":
        view_movies()
        movie_id = int(input("Enter movie ID to remove: "))
        for i, movie in enumerate(movies):
            if movie['id'] == movie_id:
                del movies[i]
                print("Movie removed successfully!")
                return
        print("Movie not found!")

    elif action == "list":
        view_movies()


def manage_showtimes():
    """Create and manage showtime schedules"""
    print("\n--- MANAGE SHOWTIMES ---")
    action = input("Enter action (add/remove/list): ")

    if action == "add":
        view_movies()
        movie_id = int(input("Enter movie ID: "))
        selected_movie = None
        for movie in movies:
            if movie['id'] == movie_id:
                selected_movie = movie
                break

        if not selected_movie:
            print("Movie not found!")
            return

        auditorium = input("Enter auditorium number: ")
        showtime = input("Enter showtime (YYYY-MM-DD HH:MM): ")

        schedule = {
            'movie': selected_movie['title'],
            'movie_id': movie_id,
            'auditorium': auditorium,
            'time': showtime
        }
        screening_schedules.append(schedule)
        print("Showtime added successfully!")

    elif action == "remove":
        view_screening_schedules()
        if screening_schedules:
            index = int(input("Enter schedule number to remove (starting from 1): ")) - 1
            if 0 <= index < len(screening_schedules):
                del screening_schedules[index]
                print("Showtime removed successfully!")
            else:
                print("Invalid schedule number!")

    elif action == "list":
        view_screening_schedules()


def set_ticket_prices():
    """Set ticket prices and apply discount policies"""
    print("\n--- TICKET PRICING ---")
    # In a real system, this would manage various ticket types and discounts
    print("Standard Ticket Price: $15.00")
    print("Student Discount: 20% off")
    print("Senior Citizen Discount: 25% off")
    print("Child Ticket: $10.00")

    new_standard = input("Enter new standard price (press enter to keep current): ")
    if new_standard:
        print(f"Standard price updated to: ${new_standard}")


def view_reports():
    """View overall booking reports and revenue summaries"""
    print("\n--- BOOKING REPORTS & REVENUE ---")

    total_bookings = len([b for b in bookings if b['status'] == 'confirmed'])
    cancelled_bookings = len([b for b in bookings if b['status'] == 'cancelled'])

    print(f"Total Confirmed Bookings: {total_bookings}")
    print(f"Cancelled Bookings: {cancelled_bookings}")

    # Calculate revenue (simplified)
    revenue = total_bookings * 15.00
    print(f"Estimated Revenue: ${revenue:.2f}")

    # Movie performance
    print("\n--- MOVIE PERFORMANCE ---")
    movie_stats = {}
    for booking in bookings:
        if booking['status'] == 'confirmed':
            movie_title = booking['movie_title']
            if movie_title not in movie_stats:
                movie_stats[movie_title] = 0
            movie_stats[movie_title] += 1

    for movie, count in movie_stats.items():
        print(f"{movie}: {count} bookings")


# =============================================
# MAIN SYSTEM INTERFACE
# =============================================

def main():
    """Main system interface"""
    print("=== CINEMA MANAGEMENT SYSTEM ===")

    # Add some sample data for testing
    sample_movie = {
        'id': 1,
        'title': 'Sample Movie',
        'genre': 'Action',
        'duration': '120 min',
        'showing': True
    }
    movies.append(sample_movie)

    sample_schedule = {
        'movie': 'Sample Movie',
        'movie_id': 1,
        'auditorium': 'A1',
        'time': '2025-10-15 18:00'
    }
    screening_schedules.append(sample_schedule)

    while True:
        print("\n=== MAIN MENU ===")
        print("1. Customer")
        print("2. Technician")
        print("3. Ticketing Clerk")
        print("4. Cinema Manager")
        print("5. Exit")

        role_choice = input("Select your role: ")

        if role_choice == "1":
            # Customer interface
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

        elif role_choice == "2":
            # Technician interface
            print("\n=== TECHNICIAN PORTAL ===")
            print("1. View Screening Schedules")
            print("2. Report Technical Issue")
            print("3. Confirm Equipment Readiness")
            print("4. Mark Equipment Maintenance")

            choice = input("Select option: ")
            if choice == "1":
                view_screening_schedules()
            elif choice == "2":
                report_technical_issue()
            elif choice == "3":
                confirm_equipment_readiness()
            elif choice == "4":
                mark_equipment_maintenance()

        elif role_choice == "3":
            # Ticketing Clerk interface
            print("\n=== TICKETING CLERK PORTAL ===")
            print("1. Book Walk-in Tickets")
            print("2. Cancel/Modify Booking")
            print("3. View Seating Availability")

            choice = input("Select option: ")
            if choice == "1":
                book_tickets_walkin()
            elif choice == "2":
                cancel_modify_booking()
            elif choice == "3":
                view_seating_availability()

        elif role_choice == "4":
            # Cinema Manager interface
            print("\n=== CINEMA MANAGER PORTAL ===")
            print("1. Manage Movies")
            print("2. Manage Showtimes")
            print("3. Set Ticket Prices")
            print("4. View Reports")

            choice = input("Select option: ")
            if choice == "1":
                manage_movies()
            elif choice == "2":
                manage_showtimes()
            elif choice == "3":
                set_ticket_prices()
            elif choice == "4":
                view_reports()

        elif role_choice == "5":
            print("Thank you for using Cinema Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run the system
if __name__ == "__main__":
    main()