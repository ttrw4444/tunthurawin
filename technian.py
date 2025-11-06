
class TechnicianSystem:
    def __init__(self):
        self.screenings = [
            {"movie": "Avengers: Endgame", "time": "7:00 PM"},
            {"movie": "Inception", "time": "9:30 PM"},
            {"movie": "Interstellar", "time": "11:45 PM"}
        ]
        self.issues = []
        self.equipment_status = {
            "Projector": "Ready",
            "Sound System": "Ready",
            "Air Conditioner": "Ready"
        }

    def view_screening_schedule(self):
        print("\n--- Upcoming Movie Screenings ---")
        for s in self.screenings:
            print(f"Movie: {s['movie']} | Time: {s['time']}")

    def report_issue(self):
        print("\n--- Report Technical Issue ---")
        issue = input("Enter the issue (projector/sound/air conditioner): ").capitalize()
        description = input("Describe the problem: ")
        self.issues.append({"equipment": issue, "description": description, "status": "Unresolved"})
        self.equipment_status[issue] = "Under Maintenance"
        print(f"Issue reported for {issue}. It is now marked as under maintenance.")

    def confirm_readiness(self):
        print("\n--- Confirm Equipment Readiness ---")
        for eq, status in self.equipment_status.items():
            print(f"{eq}: {status}")

    def mark_resolved(self):
        print("\n--- Resolve Equipment Issues ---")
        if not self.issues:
            print("No issues reported.")
            return

        for i, issue in enumerate(self.issues, 1):
            print(f"{i}. {issue['equipment']} - {issue['description']} (Status: {issue['status']})")

        choice = int(input("Enter issue number to mark as resolved: ")) - 1
        if 0 <= choice < len(self.issues):
            eq = self.issues[choice]['equipment']
            self.issues[choice]['status'] = "Resolved"
            self.equipment_status[eq] = "Ready"
            print(f"Issue for {eq} marked as resolved.")
        else:
            print("Invalid choice.")

    def menu(self):
        while True:
            print("\n=== Technician Menu ===")
            print("1. View Movie Screening Schedule")
            print("2. Report Technical Issue")
            print("3. Confirm Equipment Readiness")
            print("4. Mark Issue as Resolved")
            print("5. Exit")

            choice = input("Enter your choice: ")
            if choice == "1":
                self.view_screening_schedule()
            elif choice == "2":
                self.report_issue()
            elif choice == "3":
                self.confirm_readiness()
            elif choice == "4":
                self.mark_resolved()
            elif choice == "5":
                print("Exiting Technician System.")
                break
            else:
                print("Invalid choice. Try again.")
