# technician.py
# Cinema Management System (Technician Module)

movies = [
    {"title": "Avengers: Endgame", "time": "7:00 PM"},
    {"title": "Oppenheimer", "time": "9:30 PM"}
]

technical_issues = []


def view_upcoming_movies():
    print("\nUpcoming Movies:")
    for movie in movies:
        print(f"- {movie['title']} at {movie['time']}")


def report_issue():
    auditorium = input("Enter auditorium name: ")
    issue = input("Enter issue (projector/sound/air conditioner): ")
    technical_issues.append({"auditorium": auditorium, "issue": issue, "status": "Reported"})
    print("✅ Issue reported successfully.")


def confirm_equipment_readiness():
    print("✅ All screening equipment confirmed ready for the next show.")


def update_issue_status():
    if not technical_issues:
        print("⚠️ No issues to update.")
    else:
        for i, issue in enumerate(technical_issues):
            print(f"{i+1}. Auditorium: {issue['auditorium']}, Issue: {issue['issue']}, Status: {issue['status']}")
        choice = int(input("Select issue number to update: "))
        new_status = input("Enter new status (Under Maintenance / Resolved): ")
        technical_issues[choice-1]["status"] = new_status
        print("✅ Issue status updated successfully.")


def technician_menu():
    while True:
        print("\n=== Technician Menu ===")
        print("1. View upcoming movie screening schedules")
        print("2. Report technical issue")
        print("3. Confirm readiness of screening equipment")
        print("4. Mark equipment as under maintenance or resolved")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            view_upcoming_movies()
        elif choice == '2':
            report_issue()
        elif choice == '3':
            confirm_equipment_readiness()
        elif choice == '4':
            update_issue_status()
        elif choice == '5':
            print("👋 Exiting Technician Menu.")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    print("🎬 Welcome Technician!")
    technician_menu()
