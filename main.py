income = float(input("Enter your income: "))
expenses = float(input("Enter your expenses: "))
remaining_money = income - expenses
print("Remaining money after expenses:", remaining_money)
if remaining_money > 0:
    print("Good job! You have money left.")
elif remaining_money < 0:
    print("You should spend less.")
else:
    print("You should save some money.")
f=open("data.txt","a")
f.write(f"Income: {income}, Expenses: {expenses}, Remaining: {remaining_money}\n")
f.close()