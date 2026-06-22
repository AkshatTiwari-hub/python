#a mini project  of a expense tracker .
print(" WELCOME TO THE EXPENSE TRACKER : ")
Expenses=[]#list for expenses 
while True:
    print('**MENU**')
    print("#1.ADD EXPENSE: ")
    print("#2.VIEW AL EXPENSES: ")
    print("#3.TOTAL EXPENSES")
    print("#4.EXIT: ")
    
    choice=int(input("enter ur choice: "))
    if(choice==1): #add expense
        date=input("enter date you have done the expense: ")
        category=input("type of expense: ")
        discription=input("give more discription about the expense: ")
        amtount=float(input("enter the amount: "))

        Expense={
            "date":date,
            "category":category,
            "discription":discription,
            "amount":amtount,
        }

        Expenses.append(Expense)
        print("\n Expense added succesfully: ")


    elif(choice==2):# to view all expenses
        if(len(Expenses)==0):
            print("no expense: ")
        else:
            print("all your expense are : ")
            i=1
            for each in Expenses:
                print(f"expense number={i}-> {each["date"]},{each["category"]},{each["discription"]},{each["amount"]}")
                i+=1
    elif(choice==3):# view all expense
        for r in Expenses:
            total=total + r["amount"]

        print("\n total expenses:= ",total)
    elif(choice==4):#exit
        print("thanks for using the system: ")
        break
    else: 
        print("INVALID CHOICE : ")
        



           





