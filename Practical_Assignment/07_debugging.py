
# Shopping Bill Calculator

customer_name = input("Enter customer name: ")
product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

DISCOUNT_RATE = 0.10
GST_RATE = 0.18

subtotal = price * quantity
discount = subtotal * DISCOUNT_RATE
discounted_price = subtotal - discount
gst = discounted_price * GST_RATE
final_amount = discounted_price + gst

print("=" * 40)
print("SHOPPING BILL".center(40))
print("=" * 40)

print(f"Customer Name : {customer_name}")
print(f"Product Name  : {product_name}")
print(f"Product Price : {price:.2f}")
print(f"Quantity      : {quantity}")
print(f"Subtotal      : {subtotal:.2f}")
print(f"Discount      : {discount:.2f}")
print(f"GST           : {gst:.2f}")
print(f"Final Amount  : {final_amount:.2f}")

print("=" * 40)
