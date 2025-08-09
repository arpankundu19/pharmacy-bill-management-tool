# PHARMACY BILL MANAGEMENT TOOL

medicine = {
    "paracetamol": 214,
    "amoxicillin": 254,
    "azithromycin": 300,
    "ibuprofen": 100
}

cart = {}
total_bill = 0      

print("=== Welcome to Arpan Pharmacy ===")
print("Available medicines and prices ($ per unit):")
for med, price in medicine.items():
    print(f"{med.capitalize()} - ${price}")

while True:
    choice = input("\nEnter medicine name or (finish): ").lower()
    if choice == "finish":
        break
    if choice in medicine:
        qty = int(input(f"Enter quantity for {choice.capitalize()}: "))
        cart[choice] = cart.get(choice, 0) + qty  
    else:
        print("Medicine not available. Please choose from the list.")

for med, qty in cart.items():
    total_bill += medicine[med] * qty

discount = 0
if total_bill > 500:
    discount = total_bill * 0.1
    total_bill -= discount

print("\n=== Final Bill ===")
for med, qty in cart.items():
    print(f"{med.capitalize()} x{qty} = ${medicine[med] * qty:.2f}")
print(f"Discount Applied: ${discount:.2f}")
print(f"Total Amount: ${total_bill:.2f}")

with open("pharmacy_bill.txt", "w") as file:
    file.write("=== Arpan Pharmacy Bill ===\n")
    for med, qty in cart.items():
        file.write(f"{med.capitalize()} x{qty} = ${medicine[med] * qty:.2f}\n")
    file.write(f"Discount Applied: ${discount:.2f}\n")
    file.write(f"Total Amount: ${total_bill:.2f}\n")

print("\nBill saved to 'pharmacy_bill.txt'")
