from expense import Expense

def main():

    print(f"Running expenses Tracker")

    expense_file_path = "expense.csv"

    expense = get_user_expenses()
    print(expense)

    save_expense_to_file(expense, expense_file_path)

    summarize_expense()
    

def get_user_expenses():
    print(f"Getting user expenses")

    expense_name = input("Enter expense name: ")
    expense_amount = float(input("Enter expense amouunt: "))
    print(f"you have the entered {expense_name}, {expense_amount}")

    expense_categories=[
        "Food",
        "home",
        "work",
        "fun",
        "misc",
    ]

    while True:
        print("Select a category: ")
        for i, category_name in enumerate(expense_categories):
            print(f" {i+1}. {category_name}")

        value_range = f"[1-{len(expense_categories)}]"
        selected_index = int(input(f"Enter the selected category {value_range}: ")) - 1
        
        if i in range(len(expense_categories)):
            selected_category = expense_categories[selected_index]
            new_expense = Expense(name=expense_name, category=selected_category, amount=expense_amount)
            return new_expense
        else:
            print("Invalid category. Please try again")

def save_expense_to_file(expense: Expense, expense_file_path):
    print(f"saving user expenses {expense}")

    with open(expense_file_path, "a") as f:
        f.write(f"{expense.name},{expense.category},{expense.amount}\n")


def summarize_expense(expense_file_path):
    print(f"summarize expenses")
    expenses  = []
    with open(expense_file_path, "r") as f:
        lines = f.readlines()
        for line in lines:
            expense_name, expense_category, expense_amount = line.strip.split(",")
            line_expense = Expense(name= expense_name, category = expense_category, expense_amount=float(expense_amount))
            expenses.append(line_expense)
        print(expenses)

if __name__ == "__main__":
    main()