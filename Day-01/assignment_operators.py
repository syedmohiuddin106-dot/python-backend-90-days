# Bank Account simulation

# Initial balance
balance = 10000

print("Initial balance:", balance)

# Deposit money
balance += 5000
print("After Deposit:", balance)

# Withdraw money
balance -= 2000
print("After Withdrawal:", balance)

# Add 10% interest
balance += balance * 0.10
print("After Interest:", balance)

# Deduct service charges
balance -= 100
print("Final Balance:", balance)
