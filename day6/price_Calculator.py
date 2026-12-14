def calculate_total(price, discount=10, tax=13):

    discount_amount = price *(discount / 100)
    net_price = price - discount_amount
    tax_amount = net_price *(tax / 100)
    total_amount = net_price + tax_amount
    print(f"The final total amount after applying discount and tax is Rs. {total_amount}")

calculate_total(100)