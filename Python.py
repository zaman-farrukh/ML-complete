print("DATA TYPES")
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

print('*********************************************')

print("DICTIONARY")

user = {
    "name": 'Ali khan',
    "location": 'Islamabad',
    "date": '2024/05/09',
    "skills": ['Python', 'Pandas']
}

print(user)


print("LIST")

sales = [120, 450, 80, 990, 300]
stores = ["F-6", "G-9", "I-8", "Blue Area", "DHA"]

print('*********************************************')

print('IF ELSE')

score = 82

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

# print(grade)

Total = 0

for num in range(20):
    if num % 2 == 0:
        Total += num ** 2

print("FUNCTION")

def farrukh(text):
    return text

# print(farrukh("farrukh"))


def Function(NUM):
    return NUM * 2

print(Function(3))

print("LIST")

Nums = [1, 2, 3, 4, 5]

Nums.append(0)
Nums.extend([23, 43])
Nums.remove(1)
print(Nums)

Nums1 = {1, 2, 3, 4, 5}

print(Nums1)


tax = 0.05


def calculate_total(price):
    discount = 10
    return (price - discount) * (1 + tax)

print(calculate_total(100))

skills = ['Python', 'SQL', 'Pandas', 'Git']

skills.sort(reverse=True)

print(skills)

for i in skills:
    print(i)


ListNum1 = [2, 4, 6, 8, 10, 12]

for num in ListNum1:
    print(num * 2)

print("TUPLE")

Tup = (1, 2, 3, 4, 5)

print(Tup)

print("*********************************************************")

print("ERROR HANDLING")

# try:
#     num = int(input("Enter a name..."))
#     result = 100 / num

# except ValueError:
#     print("Invalid input, please enter digits only...")

# except ZeroDivisionError:
#     print("Cannot divide by zero...")


with open("File.txt.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)

print("ITERATORS")

nums = [10, 20, 30]

it = iter(nums)

print(next(it))
print(next(it))
print(next(it))



 







