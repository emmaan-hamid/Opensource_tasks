from decimal import Decimal

# E1: Predict, then check 7 / 2, 7 // 2, -7 // 2, 7 % 3, divmod(17, 5), 2 ** 100
print("E1: Operators")

# Predictions in the comments
print(7 / 2)          # 3.5 : Division
print(7 // 2)         # 3   : Floor Division
print(-7 // 2)        # -4  : Rounds down toward negative
print(7 % 3)          # 1   : Remainder
print(divmod(17, 5))   # (3, 2) : Quotient & Remainder
print(2 ** 100)       # 2^100 = 1267650600228229401496703205376, 2 Raised to power 100 


# E2: Split Rs 100 among 3 people with floats and round(x, 2) Show out missing paisa
print('\n')
print("E2: Split Money")

total = 100.00
person = 3

# Divide equally and then round each share to decimal place
share = round(total / person, 2)

# Calculate total amount distributed to each person
distributed = share * person

# Finding out the Missing paisa
missing = round(total - distributed, 2)

print("Each person gets Rs", share)    # Rs 33.33
print("Distributed: Rs", distributed)  # Rs 99.99
print("Missing paisa: Rs", missing)    # Rs 0.01


# E3: Add 16% sales tax before the tip Rs 1000 should give Rs 1276.00
print("\nE3: Sales Tax and Tip")

bill = 1000.00
tax_rate = 0.16
tip_rate = 0.10

# Calculation of the sales tax
tax = bill * tax_rate

# Adding tax to the bill
after_tax = bill + tax

# Calculating tip on the tax included amount
tip = after_tax * tip_rate

# Final Bill
total_bill = after_tax + tip

print("Original bill: Rs", bill)       # Rs 1000
print("Sales tax on the bill: Rs", tax)            # Rs 160
print("Tip provided: Rs", tip)                  # Rs 116
print("Final bill: Rs", total_bill)    # Rs 1276.00


# E4: Explain why Decimal(0.1) and Decimal("0.1") print different values
print("\nE4: Decimal Precision")

# Float 0.1 stored in the Decimal(0.1) is stored as a binary approximation
print(Decimal(0.1))

# Float "0.1" stored in the Decimal("0.1") is stored as the string which represent the exact decimal value
print(Decimal("0.1"))

# Reason
# Decimal(0.1) converts the existing float point approx
# Decimal("0.1") converts the exact decimal string as it is in the double quote
# Due to this difference in the string and float approx it prints different values