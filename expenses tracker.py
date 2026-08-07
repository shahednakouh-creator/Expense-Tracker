def add():
    lo='yes'
    while lo=='yes':
        ans1=str(input('Expense name: '))
        am=int(input('Amount: '))
        expenses[ans1]=am
        print('added success')
        lo=str(input('do you want to add more(yes/no): '))
        
def show():
    if not expenses:
        print("No expenses.")
    else:
        print('===== Expenses =====')
        for key,value in expenses.items():
            print(f'{key:<7} : {value:<3}SAR \n')
def search():
    exp=str(input('enter the expense name: '))
    if exp in expenses:
        print(expenses[exp],'SAR')
    else:
        print('expense not found')
def delete():
    de=str(input('enter the expense you want to delete: '))
    if de in expenses:
        del expenses[de]
        print('delete success')
    else:
        print('not found')
def total():
    total=0
    if not expenses:
        print("No expenses.")
    else:
        for key,value in expenses.items():
            total+=value
        print('Total expenses:',total,'SAR')
        
    
expenses={}
while True:
    print('===== Expense Tracker =====\n 1. Add Expense\n 2. Show Expenses\n 3. Search Expense\n 4. Delete Expense\n 5. Total Expenses\n 6. Exit')
    ans=int(input('choose: '))
    if ans==1:
        add()
    elif ans==2:
        show()
    elif ans==3:
        search()
    elif ans==4:
        delete()
    elif ans==5:
        total()
    elif ans==6:
        break





