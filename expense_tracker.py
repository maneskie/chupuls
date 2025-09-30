#Expense Tracker

total_expense = 0
expenses = [0]

while True:
    if total_expense <= 6000:
        expense = (float(input("Input your expenses today: ")))
        expenses.append(expense)
        total_expense += expense
        print("Your Total Expense this month: ", str(total_expense))
    else:
        expense = (float(input("Input your expenses today: ")))
        expenses.append(expense)
        total_expense += expense
        print("Your Total Expense this month: ", str(total_expense))
        print("Your Total Budget is over the limit!!")