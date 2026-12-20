# Student Expense & Savings Calculator

# 1. Student Information
student_name = input("Student Name: ")

# 2. Monthly Income
monthly_income = float(input("Monthly Income (in Rs.): "))  # Greater than 0
if monthly_income <= 0:
    print("Invalid input. Please enter a positive value for monthly income.")
    exit()

# 3. Monthly Expenses
rent = float(input("Monthly Rent (in Rs.): "))
food = float(input("Monthly Food Expenses (in Rs.): "))
transport = float(input("Monthly Transport Expenses (in Rs.): "))
internet = float(input("Monthly Internet Expenses (in Rs.): "))
education = float(input("Monthly Education Expenses (in Rs.): "))
other_expenses = float(input("Other Monthly Expenses (in Rs.): "))

# 4. Duration
duration = int(input("Duration (in months): "))

# 5. Processing and Calculations
total_monthly_expenses = 0
total_monthly_expenses += (
    rent + food + transport + internet + education + other_expenses
)
monthly_savings = monthly_income - total_monthly_expenses
daily_average_expenses = total_monthly_expenses / 30  # Assuming 30 days in a month
savings_percentage = (
    (monthly_savings / monthly_income) * 100 if monthly_income > 0 else 0
)
expense_percentage = (
    (total_monthly_expenses / monthly_income) * 100 if monthly_income > 0 else 0
)
total_income = monthly_income * duration
total_expenses = total_monthly_expenses * duration
total_savings = monthly_savings * duration
yearly_savings = monthly_savings * 12  # Assuming 12 months in a year

# 6. Monthly Report

print()
print("=" * 40)
print("    STUDENT EXPENSE & SAVINGS REPORT")
print("=" * 40)
print()

print("Student Name:", student_name)
print("Duration:", duration, "Months")
print()

print("-" * 10, "MONTHLY EXPENSES", "-" * 10)
print()

print("Monthly Income: Rs.", monthly_income)
print("Rent: Rs.", rent)
print("Food: Rs.", food)
print("Transport: Rs.", transport)
print("Internet: Rs.", internet)
print("Education: Rs.", education)
print("Other Expenses: Rs.", other_expenses)
print()

print("-" * 10, "MONTHLY SUMMARY", "-" * 10)
print()

print("Total Monthly Expenses: Rs.", total_monthly_expenses)
print("Monthly Savings: Rs.", monthly_savings)
print("Daily Average Expenses: Rs.", round(daily_average_expenses, 2))
print("Savings Percentage: ", round(savings_percentage, 2), "%")
print("Expense Percentage: ", round(expense_percentage, 2), "%")

# 7. Savings Projection
print()
print("-" * 10, "SAVINGS PROJECTION", "-" * 10)
print()

print("Total Income: Rs.", total_income)
print("Total Expenses: Rs.", total_expenses)
print("Total Savings: Rs.", total_savings)
print("Yearly Savings: Rs.", yearly_savings)
print()

# 8. End of Report
print("=" * 40)
print("        END OF FINANCIAL REPORT")
print("=" * 40)
