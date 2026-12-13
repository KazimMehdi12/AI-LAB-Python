def compute_units_cost(units):

    if units <= 100:
        cost = units * 12

    elif units <= 300:
        cost = (100 * 12) + ((units - 100) * 18)

    else:
        cost = (100 * 12) + (200 * 18) + ((units - 300) * 25)

    return cost


def compute_bill(units, tax_rate=0.17, fixed_charge=150):

    slab_cost = compute_units_cost(units)
    tax = slab_cost * tax_rate
    total = slab_cost + tax + fixed_charge

    return total


# Get input and validate
user_input = input("Enter electricity units: ")

if user_input.isdigit():

    units = int(user_input)

    # First bill: Default arguments
    tax_rate = 0.17
    fixed_charge = 150

    slab_cost = compute_units_cost(units)
    tax = slab_cost * tax_rate
    total = compute_bill(units)

    print("\nBILL 1: Default")
    print("Units:", units)
    print("Slab Cost:", slab_cost)
    print("Tax:", tax)
    print("Fixed Charge:", fixed_charge)
    print("Total:", total)

    # Second bill: Override tax rate
    tax_rate = 0.10
    fixed_charge = 150

    total = compute_bill(units, tax_rate=tax_rate)

    print("\nBILL 2: Tax Rate 10%")
    print("Units:", units)
    print("Slab Cost:", slab_cost)
    print("Tax:", slab_cost * tax_rate)
    print("Fixed Charge:", fixed_charge)
    print("Total:", total)

    # Third bill: Override both defaults
    tax_rate = 0.05
    fixed_charge = 200

    total = compute_bill(units, tax_rate=tax_rate, fixed_charge=fixed_charge)

    print("\nBILL 3: Tax Rate 5%")
    print("Units:", units)
    print("Slab Cost:", slab_cost)
    print("Tax:", slab_cost * tax_rate)
    print("Fixed Charge:", fixed_charge)
    print("Total:", total)

else:
    print("Invalid input! Enter a non-negative whole number.")



#  Example: If units = 350:
#  First 100 = 100 × 12 = 1200
#  Next 200 = 200 × 18 = 3600
#  Remaining 50 = 50 × 25 = 1250
#  Total slab cost = 6050.