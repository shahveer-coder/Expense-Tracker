expenses = []

while True:

    print("\n" + "=" * 50)
    print("           EXPENSE TRACKER")
    print("=" * 50)
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expense")
    print("4. Delete Expense")
    print("5. Show Total Expense")
    print("6. Exit")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:

        category = input("Category: ")
        amount = int(input("Amount: "))

        expense = {
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        print("\n" + "-" * 50)
        print("Expense Added Successfully!")
        print("-" * 50)

    elif choice == 2:

        if len(expenses) == 0:

            print("\n" + "-" * 50)
            print("No Expenses Available")
            print("-" * 50)

        else:

            print("\n" + "-" * 50)
            print("Expense List")
            print("-" * 50)

            count = 1

            for expense in expenses:
                print(f"{count}. Category : {expense['category']}")
                print(f"   Amount   : Rs. {expense['amount']}")
                print("-" * 50)
                count += 1

    elif choice == 3:

        if len(expenses) == 0:

            print("\n" + "-" * 50)
            print("No Expenses Available")
            print("-" * 50)
            continue

        search = input("Enter Category to Search: ")

        found = False

        for expense in expenses:

            if expense["category"].lower() == search.lower():

                print("\n" + "-" * 50)
                print("Expense Found!")
                print("Category :", expense["category"])
                print("Amount   : Rs.", expense["amount"])
                print("-" * 50)

                found = True
                break

        if found == False:

            print("\n" + "-" * 50)
            print("Expense Not Found!")
            print("-" * 50)

    elif choice == 4:

        if len(expenses) == 0:

            print("\n" + "-" * 50)
            print("No Expenses Available")
            print("-" * 50)
            continue

        print("\nCurrent Expenses\n")

        count = 1

        for expense in expenses:
            print(f"{count}. {expense['category']} - Rs. {expense['amount']}")
            count += 1

        delete = int(input("\nEnter Expense Number to Delete: "))

        if 1 <= delete <= len(expenses):

            del expenses[delete - 1]

            print("\n" + "-" * 50)
            print("Expense Deleted Successfully!")
            print("-" * 50)

        else:

            print("\n" + "-" * 50)
            print("Invalid Expense Number!")
            print("-" * 50)

    elif choice == 5:

        if len(expenses) == 0:

            print("\n" + "-" * 50)
            print("No Expenses Available")
            print("-" * 50)

        else:

            total = 0

            for expense in expenses:
                total += expense["amount"]

            print("\n" + "=" * 50)
            print("            TOTAL EXPENSE")
            print("=" * 50)
            print("Total Amount : Rs.", total)
            print("=" * 50)

    elif choice == 6:

        print("\n" + "=" * 50)
        print("Thank You For Using Expense Tracker")
        print("=" * 50)
        break

    else:

        print("\n" + "-" * 50)
        print("Invalid Choice!")
        print("Please Enter A Number Between 1 and 6.")
        print("-" * 50)