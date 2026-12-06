"""
main.py
Productivity Management System - main menu.
Run this file to start the application: python main.py
"""

import task_manager
import report


def show_menu():
    """Print the main menu."""
    print("\n" + "=" * 36)
    print("   PRODUCTIVITY MANAGEMENT SYSTEM")
    print("=" * 36)
    print("1. Add New Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. View Productivity Report")
    print("7. Generate Charts")
    print("8. Exit")


def main():
    """Load the tasks and run the menu until the user exits."""
    tasks = task_manager.load_tasks()

    try:
        while True:
            show_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                task_manager.add_task(tasks)
            elif choice == "2":
                task_manager.view_tasks(tasks)
            elif choice == "3":
                task_manager.update_task(tasks)
            elif choice == "4":
                task_manager.delete_task(tasks)
            elif choice == "5":
                task_manager.search_task(tasks)
            elif choice == "6":
                report.show_report(tasks)
            elif choice == "7":
                report.generate_charts(tasks)
            elif choice == "8":
                print("\nThank you for using the Productivity Management System.")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 8.")

            if choice in ("1", "2", "3", "4", "5", "6", "7"):
                input("\nPress Enter to continue...")

    except KeyboardInterrupt:
        print("\n\nProgram closed by the user.")
    except EOFError:
        print("\n\nProgram closed.")


if __name__ == "__main__":
    main()
