import datetime

# import items



print("🛒 Welcome to Kavin's Store 🛒")
print("------------------------------")

customer_name = input("Enter customer name:")

items = []
total = 0.0

while True:
    product = input("Enter product name:")
    quantity = input("Enter quantity:")
    price = input("Enter price:")

    amount = float(quantity) * float(price)
    total += amount
    items.append((product, quantity, price, amount))


    more = input("Add another item? (yes/no):").lower()
    if more != "yes":
        break

discount = 0
if total > 500:
    discount = total * 0.1
    total -= discount

print("\n\n ----- KAVIN'S STORE BILL -----")
print("Customer Name:", customer_name)
print("Date & Time:", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("------------------------------------------------------")
print(f"{'Item':<15}{'Qty':<8}{'price':<10}{'Total':<10}")
print("------------------------------------------------------")

for item in items:
    name, quantity, price, amount = item
    print(f"{name:<15}{quantity:<8}{price:<10}{amount:<10.2f}")

print("------------------------------------------------------")
print(f"{'Discount:':<25} ₹{discount:.2f}")
print(f"{'Final Total:':<25} ₹{total:.2f}")
print("------------------------------------------------------")
print("🎉 Thank you for shopping with Kavin's Store ! 🎉")