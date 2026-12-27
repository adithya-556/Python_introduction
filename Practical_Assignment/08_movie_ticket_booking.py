movie = input("Enter movie name: ")
quantity = int(input("Enter number of tickets: "))
price = float(input("Enter ticket price: "))

DISCOUNT_RATE = 0.10
GST_RATE = 0.18
BOOKING_FEE = 30

subtotal = price * quantity
discount = subtotal * DISCOUNT_RATE
discounted_amount = subtotal - discount
gst = discounted_amount * GST_RATE
booking_charges = quantity * BOOKING_FEE

final_amount = discounted_amount + gst + booking_charges

print(f"Movie: {movie}")
print(f"Tickets: {quantity}")
print(f"Final Amount: Rs. {final_amount:.2f}")