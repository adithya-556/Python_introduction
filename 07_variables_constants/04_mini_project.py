# we are building a mini project with variables and constants
# E-commerce billing system

#products 
product_name = "mobile phone"
product_price = 12000
quantity = 2

# fixed discount
DISCOUNT_RATE =0.10

# calculations
subtotal = product_price * quantity
discount = subtotal * DISCOUNT_RATE
final_amount = subtotal - discount

#values display on screen
print(product_name)
print(quantity)
print(product_price)
print(subtotal)
print(discount)
print(final_amount)

