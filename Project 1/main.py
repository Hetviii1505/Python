# Expense Tracker Project 

expenses = [] # List of expenses in form of dictionaries 
print("Welcome to Expense Tracker :) \nKharcha karo, par soch samajh ke aur record rakhna na bhoolo!")

while True:
    print("\nOptions:")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Expense")
    print("4. Exit")

    choice = int(input("Choose an option (1-4): "))
# ADD Expense
    if(choice == 1):
        date = input("Kis date par kharcha kiya tha?")
        category = input("Kharcha kis cheez ka tha? (e.g., Food, Transport, Entertainment)")
        description = input("Thoda aur detail do (optional): ")
        amount = float(input("Kitna kharcha hua? (in INR): "))

        expense= {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)
        print("\n Expenses added successfully!")

# VIEW Expenses 
    elif(choice==2):
        if(len(expenses)==0):
            print("\nNO Expenses Added. Jao pehle kharcha karo.")
        else:
            print("\n Your Enpenses:")
            count = 1
            for eachKharcha in expenses:
                print(f"kharcha Number {count} :\nDate: {eachKharcha['date']}, \nCategory: {eachKharcha['category']}, \nDescription: {eachKharcha['description']}, \nAmount: {eachKharcha['amount']}")
                count += 1

# VIEW Total Expense
    elif(choice==3):
        totalExpense = sum(eachKharcha['amount'] for eachKharcha in expenses)
        print(f"\nYour Total Expense is: INR {totalExpense}")

# EXIT
    elif(choice==4):
        print("Thanks for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Please select a valid option (1-4).")