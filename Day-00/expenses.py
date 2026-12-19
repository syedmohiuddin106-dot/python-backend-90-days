print("Monthly Expense Calculator")
print("-" * 30)
print("Monthly Income: Rs.", 15000)
print("Monthly Expenses: Rs.", 5000 + 3000 + 1500 + 500 + 1000)
print("Monthly Savings: Rs.", 15000 - (5000 + 3000 + 1500 + 500 + 1000))
print("Yearly Income: Rs.", 15000 * 12)
print("Yearly Expenses: Rs.", (5000 + 3000 + 1500 + 500 + 1000) * 12)
print("Yearly Savings: Rs.", (15000 - (5000 + 3000 + 1500 + 500 + 1000)) * 12)
print(
    "Savings Percentage: ",
    round(((15000 - (5000 + 3000 + 1500 + 500 + 1000)) / 15000) * 100, 2),
    "%",
)
