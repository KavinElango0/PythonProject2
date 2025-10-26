#           Billing system

#  Input section (str, int, float)
try:
    product_name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    # Calculation (int + float)
    total_price = price * quantity

    #  Boolean for discount
    is_discount = total_price > 500  # Apply discount if total > int

    #  Apply discount if True
    if is_discount:
        discount = total_price * 0.1  # 10% discount
        total_price -= discount

    # Output (Str + Number)
    print("\n🧾 -----BILL SUMMARY -----")
    print("Product Name:", product_name)
    print("Quantity    :", quantity)
    print("price       :", price)
    print("Discount    :", is_discount)
    print("Total Price :", total_price)
    print("---------------------------")

except errovali:
    print("invalid input")