amount = float(input("Enter purchase amount: "))

if amount < 2000:
    discount = amount * 0.05
elif amount <= 5000:
    discount = amount * 0.10
else:
    discount = amount * 0.15

after_discount = amount - discount
gst = after_discount * 0.05
final = after_discount + gst

print("Purchase amount:", amount)
print("Discount:", discount)
print("GST:", gst)
print("Final amount:", final)