
total = 0.0

print("================================")
print("       EXPENSE TRACKER")
print("================================")

while True:
    user_input = input(
        "Enter expense amount (or 'quit' to stop): "
    )

    if user_input.lower() == "quit":
        break

    try:
        expense = float(user_input)

        if expense <= 0:
            print("Please enter a positive amount.")
            continue

        total += expense

        print("Expense Added Successfully!")
        print("Current Total: Rs.", round(total, 2))

    except ValueError:
        print("Invalid input! Please enter a number.")

print("--------------------------------")
print("Final Total Spent: Rs.", round(total, 2))
print("Thank you for using Expense Tracker!")
print("--------------------------------")
