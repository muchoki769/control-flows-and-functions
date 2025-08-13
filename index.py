def calculate_discount(price, discount_percent):
    if discount_percent >= 20:    
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price



# Answ for Question  2
price =float(input("Enter the Original price of the item: "))
discount_percent=float(input("Enter the discount percentage: "))

final_price = calculate_discount(price, discount_percent)

if discount_percent >= 20:
    print(f"After applying a {discount_percent}% discount,the final price is: ${final_price:.2f}")
else:
    print(f"No discount applied, the price remain: ${price:.2f}")




        