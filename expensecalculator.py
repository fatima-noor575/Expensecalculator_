members = []
expenses = {}
descriptions = {}

def add_members():
    num = int(input("Enter the number of members: "))
    for i in range(num):
        name = input("Enter the name of member {}: ".format(i + 1))
        members.append(name)        
    choice= int(input("enter 1 for back to the home page and 2 for the exit"))
    if choice == 1:
         calculate()

    else :
          exit()  # Call calculate() after adding members to continue the program flow


def add_expenses():
    if not members:
        print("No members available. Add members first.")
        return
    for member in members:
        description = input("Enter the description of the expense for {}: ".format(member))
        expense = float(input("Enter the expense for {}: ".format(member)))
        expenses[member] = expense
        descriptions[member] = description        
    choice= int(input("enter 1 for back to the home page and 2 for the exit"))
    if choice == 1:
          calculate()
    else :
          exit()  # Call calculate() after adding expenses to continue the program flow

def view_total_expenses_report():
    if not expenses:
        print("No expenses recorded.")
        return
    total = sum(expenses.values())
    print("Total expenses: {}".format(total))
    for member, amount in expenses.items():
        print("{}: {}".format(member, amount))    
    choice= int(input("enter 1 for back to the home page and 2 for the exit"))
    if choice == 1:
          calculate()
    else :
          exit()  # Call calculate() after viewing total expenses report to continue the program flow

def view_individual_expenses_report():
    if not expenses:
        print("No expenses recorded.")
        return
    for member in members:
        print("{}: {} - {}".format(member, descriptions.get(member, "No description"), expenses.get(member, 0))) 
    choice= int(input("enter 1 for back to the home page and 2 for the exit"))
    if choice == 1:
          calculate()
    else :
          exit()  # Call calculate() after viewing individual expenses report to continue the program flow
def expense_per_member():
                         if not expenses:
                              print("No expenses recorded.")
                              return
                         total_expense = sum(expenses.values())
                         num_members = len(members)
                         if num_members == 0:
                              print("No members available.")
                              return
                         amount_per_member = total_expense / num_members
                         print("Total expense: {}".format(total_expense))
                         print("Amount each member has to pay: {}".format(amount_per_member))
                         for member in members:
                              balance = expenses.get(member, 0) - amount_per_member
                              if balance > 0:
                                   print("{} should receive {} from the group.".format(member, balance))
                              elif balance < 0:
                                   print("{} should pay {} to the group.".format(member, -balance))
                              else:
                                   print("{} is settled up.".format(member))
                         choice= int(input("enter 1 for back to the home page and 2 for the exit"))
                         if choice == 1:
                           calculate()
                         else :
                           exit()  # Call calculate() after calculating amounts to continue the program flow
def exit():
     print("Exiting the program.")
     quit()
def calculate():
     print("1 to add memebers")
     print("2 to add expenses")
     print("3 to view total expenses report")
     print("4 to view individual expenses report")
     print("5 to calculate amount what each member has to pay or to which member the amount has to be paid")
     print("6 to exit")
     choice =int(input("Enter your choice: "))
     if choice == 1:
          add_members()  
     elif choice == 2:
          add_expenses()
     elif choice == 3:
          view_total_expenses_report()
     elif choice == 4:
          view_individual_expenses_report()
     elif choice == 5:
          expense_per_member()
     elif choice == 6:
          exit()
     else: 
          print("Invalid choice. Please try again.")
     
calculate()    

     


