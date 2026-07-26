import csv

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. Show All Expenses")
    print("3. Show Total")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = input("Enter Amount: ₹")
        category = input("Enter Category: ")
        date = input("Enter Date (DD-MM-YYYY): ")

        with open("expenses.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([category, amount, date])

        print("Expense Added Successfully!")

    elif choice == "2":
        try:
            with open("expenses.csv", "r") as file:
                reader = csv.reader(file)

                print("\nCategory\tAmount\tDate")
                print("-" * 35)

                for row in reader:
                    if row:
                        print(f"{row[0]}\t\t₹{row[1]}\t{row[2]}")

        except FileNotFoundError:
            print("No Expenses Found!")

    elif choice == "3":
        total = 0

        try:
            with open("expenses.csv", "r") as file:
                reader = csv.reader(file)

                for row in reader:
                    if row:
                        total += float(row[1])

            print(f"\nTotal Expenses: ₹{total:.2f}")

        except FileNotFoundError:
            print("No Expenses Found!")

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
