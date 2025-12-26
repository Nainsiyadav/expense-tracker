# Expense Tracker project 

expenseslist=[] #list of expenses in the form of dictionery
print(" Welcome to Expense tracker:")

while True:
    print("========MENU=======")
    print("1. Add Expense")
    print("2. View All Expense")
    print("3. View Total Expense")
    print("4. Exit")

    choice=int(input("please Enter your choice :"))

#ADD Expense
    if(choice == 1):
        date= input("Enter date :")
        category= input("Enter type of Expense (food, travel,mekeup,books)")
        discription= input("Enter more details :")
        amount= float(input("Enter the amount :"))

        expense= {
            "date": date,
            "category": category,
            "discription": discription,
            "amount": amount
        }

        expenseslist.append(expense)
        print("\n Expenses added succesfully")
 # 2. View all Expenses

    if(choice == 2):
        if(len(expenseslist)==0):
            print("NO EXPENSES ADDED") 
        else:
            print("=====YOUR ALL EXPENSE=====")
            count= 1
            for eachexpenses in expenseslist:
                print(f"Expense number {count} ->{eachexpenses["date"]},{eachexpenses["category"]},{eachexpenses["discription"]},{eachexpenses["amount"]}")
                count= count+1
#3. View Total Spending 
    if(choice == 3):
        total= 0
        for eachexpenses in expenseslist:
            total = total + eachexpenses["amount"]

        print("\n TOTAL EXPENSE =",total)


 #4. EXIT
    elif(choice == 4):
        print("THANKYOU FOR USING MY SYSTEM")
        break
    else:
        print("INVALID CHOICE.TRY AGAIN")                  
             

