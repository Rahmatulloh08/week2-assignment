print("=== ELECTRONICS STORE CHECKOUT ===")
a = input("Enter customer name: ")
b = input("Is the customer a member? (yes/no): ").lower()
c = (b == "yes")
d = float(input("Enter total previous purchases: "))
print("\nEnter details for 3 electronics items:")
e1 = input("\nItem 1 name: ")
e2 = float(input("Item 1 price: "))
e3 = int(input("Item 1 quantity: "))
f1 = input("\nItem 2 name: ")
f2 = float(input("Item 2 price: "))
f3 = int(input("Item 2 quantity: "))
g1 = input("\nItem 3 name: ")
g2 = float(input("Item 3 price: "))
g3 = int(input("Item 3 quantity: "))
h1 = e2 * e3
h2 = f2 * f3
h3 = g2 * g3
subtotal = h1 + h2 + h3
total_items = e3 + f3 + g3
i = c
j = (total_items > 5)
k = (d >= 1000000)
i2 = i * 0.10 * subtotal
j2 = j * 0.05 * subtotal
k2 = k * 0.03 * subtotal
td = i2 + j2 + k2
sd = subtotal - td
tr = 0.12
ta = sd * tr
sh = (sd <= 500000) * 25000
fs = (sd > 500000)
ft = sd + ta + sh
ts = td + (fs * 25000)
print("\n" + "=" * 55)
print(f"Customer Name: {a}")
print(f"Membership Status: {'Member' if c else 'Non-member'}")
print("=" * 55)
print("Itemized Purchases:")
print(f" - {e1} (x{e3}): {e2:.2f} sum each | Total: {h1:.2f}")
print(f" - {f1} (x{f3}): {f2:.2f} sum each | Total: {h2:.2f}")
print(f" - {g1} (x{g3}): {g2:.2f} sum each | Total: {h3:.2f}")
print("=" * 55)
print(f"Subtotal (before discounts): {subtotal:.2f} sum\n")
print("Discounts and Eligibility:")
print(f"Member Discount Eligible: {i} | Amount: {i2:.2f}")
print(f"Bulk Discount Eligible:   {j} | Amount: {j2:.2f}")
print(f"Loyalty Discount Eligible:{k} | Amount: {k2:.2f}")
print(f"Total Discounts: {td:.2f}")
print(f"Subtotal after Discounts: {sd:.2f}\n")
print(f"Tax (12%): {ta:.2f}")
print(f"Shipping: {sh:.2f} | Free Shipping Eligible: {fs}")
print("-" * 55)
print(f"FINAL TOTAL: {ft:.2f} sum")
print(f"Total Saved: {ts:.2f} sum")
print("=" * 55)
print("Thank you for shopping with us!")
