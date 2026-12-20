# Shopping Bill Calculator

# Input
notebook_price = 40
notebook_quantity = 5

pen_price = 10
pen_quantity = 10

pencil_price = 5
pencil_quantity = 4

bag_price = 800
bag_quantity = 1

discount_percentage = 10  # Discount on the entire bill

# Processing
notebook_cost = notebook_price * notebook_quantity
pen_cost = pen_price * pen_quantity
pencil_cost = pencil_price * pencil_quantity
bag_cost = bag_price * bag_quantity

total_bill = notebook_cost + pen_cost + pencil_cost + bag_cost

discount_amount = total_bill * discount_percentage / 100
final_amount = total_bill - discount_amount

# Output
print("Shopping Bill")
print("-" * 30)

print("Notebook Cost: Rs.", notebook_cost)
print("Pen Cost: Rs.", pen_cost)
print("Pencil Cost: Rs.", pencil_cost)
print("Bag Cost: Rs.", bag_cost)

print("-" * 30)

print("Total Bill: Rs.", total_bill)
print("Discount Amount: Rs.", discount_amount)
print("Final Payable Amount: Rs.", final_amount)
