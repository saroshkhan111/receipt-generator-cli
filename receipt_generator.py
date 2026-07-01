# Create a receipt for customer Ali.

# ========== RECEIPT ==========
# Customer: Ali
# -----------------------------
# Notebook : Rs. 250
# Pen : Rs. 50
# Bag : Rs. 1200
# -----------------------------
# Total : Rs. 1500
# =============================
# Thank you for shopping!
# Visit again.

# Create a variable for customer name.
customer_name = "Ali"

#Create variable for Item 1
item1 = "Notebook"

#Create variable for Item 2
item2 = "Pen"

#Create variable for Item 3
item3 = "Bag"

#Create variable for Price 1
price1 = 250
price2 = 50
price3 = 1200

#Create variable for Total
total_price = price1 + price2 + price3

#print the reciept header
print("========== RECEIPT ==========")

#pass variable customer_name
print("Customer:", customer_name)

#print - line
print("-----------------------------")

#print Notebook
print(item1,price1, sep=" : Rs. ")

#print Pen
print(item2 , price2, sep=" : Rs. ")

#print Bag
print(item3, price3, sep= " : Rs. ")

print("-----------------------------")
print("Total", total_price, sep= " : Rs. ")
print("=============================")
print("Thank you for shopping!\nVisit again.")











