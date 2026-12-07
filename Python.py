price = 249
qty = 3
name = "Basmati Rice"
in_stock = True
discount = None
total = price * qty

print(type(total), total)
print(f"{name}: {qty} x{price: .2f} = {total:,.2f}")
print("10" + "5")
print(int("10") + int("6"))
print(name.lower())
print(name.upper())
print(name.replace('Basmati', 'Flour'))
print(name.strip())
print(name.split(" "))

print(name[0:7])
print(name[0:1])

print("rice" in name.lower())
print(0.1+0.4 == 0.5)

