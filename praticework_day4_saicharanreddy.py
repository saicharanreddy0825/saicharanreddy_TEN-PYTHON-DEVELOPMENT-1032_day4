# DAY 4 PRACTICE WORK

# 1 Maximum of Three Numbers
print("\n1. Maximum of Three Numbers")

a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))
c = int(input("Enter Third Number: "))

if a > b and a > c:
    print("Maximum =", a)
elif b > c:
    print("Maximum =", b)
else:
    print("Maximum =", c)


# 2 Calculator
print("\n2. Calculator")

a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))

print("Addition =", a + b)
print("Subtraction =", a - b)
print("Multiplication =", a * b)
print("Division =", a / b)


# 3 Prime Number
print("\n3. Prime Number")

n = int(input("Enter Number: "))

count = 0

for i in range(1, n + 1):
    if n % i == 0:
        count += 1

if count == 2:
    print("Prime")
else:
    print("Not Prime")


# 4 Factorial
print("\n4. Factorial")

n = int(input("Enter Number: "))

fact = 1

for i in range(1, n + 1):
    fact = fact * i

print("Factorial =", fact)


# 5 Fibonacci
print("\n5. Fibonacci")

n = int(input("Enter Terms: "))

a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

print()


# 6 Student Grade
print("\n6. Student Grade")

marks = int(input("Enter Marks: "))

if marks >= 90:
    print("Grade A")

elif marks >= 75:
    print("Grade B")

else:
    print("Grade C")


# 7 Even / Odd
print("\n7. Even / Odd")

n = int(input("Enter Number: "))

if n % 2 == 0:
    print("Even")
else:
    print("Odd")


# 8 Temperature Converter
print("\n8. Temperature Converter")

c = float(input("Enter Celsius: "))

f = (c * 9/5) + 32

print("Fahrenheit =", f)


# 9 Square and Cube
print("\n9. Square and Cube")

n = int(input("Enter Number: "))

square = lambda x: x*x
cube = lambda x: x*x*x

print("Square =", square(n))
print("Cube =", cube(n))


# 10 Password Validation
print("\n10. Password Validation")

password = input("Enter Password: ")

if len(password) >= 8:
    print("Valid Password")
else:
    print("Invalid Password")


# 11 ATM Balance
print("\n11. ATM Balance")

balance = int(input("Enter Balance: "))

print("Current Balance =", balance)


# 12 Electricity Bill
print("\n12. Electricity Bill")

units = int(input("Enter Units: "))

bill = units * 5

print("Bill =", bill)


# 13 Voting Eligibility
print("\n13. Voting Eligibility")

age = int(input("Enter Age: "))

if age >= 18:
    print("Eligible")

else:
    print("Not Eligible")


# 14 Area Calculator
print("\n14. Area Calculator")

length = float(input("Enter Length: "))
breadth = float(input("Enter Breadth: "))

print("Area =", length * breadth)


# 15 Payroll
print("\n15. Payroll")

salary = int(input("Enter Salary: "))

hra = salary * 0.10

print("Total Salary =", salary + hra)
