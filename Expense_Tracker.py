import csv

print("WELCOME TO EXPENSE TRACKER")

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = input("Enter amount: ")

        with open("expenses.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, amount])

        print("Expense saved successfully!")

    elif choice == "2":
        print("\nYOUR EXPENSES")

        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)

            total = 0

            for row in reader:
                print(row[0], "-", row[1])
                total = total + float(row[1])

            print("Total Expense:", total)

    elif choice == "3":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice!")
