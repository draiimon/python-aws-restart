# Checking a package shipping cost

packageWeight = float(input("Enter package weight in kg: "))

if packageWeight <= 2:
    print("Package type: Light")
    print("Shipping cost: $5")
elif packageWeight <= 5:
    print("Package type: Medium")
    print("Shipping cost: $10")
else:
    print("Package type: Heavy")
    print("Shipping cost: $15")
