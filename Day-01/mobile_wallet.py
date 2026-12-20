# Mobile Wallet Simulation

# Input
customer_name = input("Enter your Name: ")
initial_balance = float(input("Enter your Initial Balance: "))
recharge_amount = float(input("Enter the Recharge Amount: "))
shopping_expense = float(input("Enter the Shopping Expense: "))
food_expense = float(input("Enter the Food Expense: "))
cashback_rate = float(input("Enter Cashback Rate: "))  # shopping expense only
cashback = shopping_expense * cashback_rate / 100
service_charge = int(input("Enter Service Charge: "))
# Processing
final_balance = initial_balance

final_balance += recharge_amount
final_balance -= shopping_expense
final_balance -= food_expense
final_balance += cashback
final_balance -= service_charge

# output
print()
print("Mobile Wallet Report")
print("-" * 30)
print("Customer Name:", customer_name)
print("Initial Balance:", initial_balance)
print("Recharge Amount:", recharge_amount)
print("Shopping Expense:", shopping_expense)
print("Food Expense:", food_expense)
print("Cashback:", cashback)
print("Service Charge:", service_charge)
print("Final Balance:", final_balance)
