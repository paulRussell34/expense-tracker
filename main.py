def main():
    while True:
        print("\nExpense Tracker")
        print("1. Add income")
        print("2. Add expense")
        print("3. View balance")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            print("Add income (coming soon)")
        elif choice == "2":
            print("Add expense (coming soon)")
        elif choice == "3":
            print("View balance (coming soon)")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()