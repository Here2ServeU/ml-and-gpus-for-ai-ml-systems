"""A pricier machine can be the cheaper one. Practice prices."""
for name, hours, price in [("slow GPU", 30, 1.00), ("fast GPU", 6, 4.00)]:
    print(f"{name}: {hours} hours x ${price:.2f} = ${hours * price:.2f}")
