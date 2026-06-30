expensesList = [] #list of expenses in form of dictionary
print(" Welcome to Expense Tracker : ")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total expenses")
    print("4. Exit")

    choice= int(input("Please Enter Your Choice : "))

#ADD Expense
    if(choice == 1):
        date= input("enter the date at which u spend money: ")
        category= input("what type of expense? (Food, Travel, Makeup, Books): ")
        description= input("elaborate ur detail ")
        amount= float(input("Enter the amount: "))

        expense= {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)
        print(" \n DONE bro. Expense is added succesfully")

# 2. VIEW ALL EXPENSES
    elif(choice == 2):
        if( len(expensesList)==0 ):
            print("No Expenses Added. Jao pehle khrcha karo. ")
        else:
           print("===== Ye y apka sara expense ======")
           count= 1
           for i in expensesList:
                print(f"Kharcha Number {count} -> {i["date"]}, {i["category"]}, {i["description"]}, {i["amount"]} ")
                count= count+1

# 3. View TOtal Spending
    elif(choice == 3):
        total= 0
        for a in expensesList:
            total = total + a["amount"]

        print("\n TOTAL KHRCHA = ", total)

#4. EXIT
    elif(choice == 4):
        print("thnx for using our services")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN")