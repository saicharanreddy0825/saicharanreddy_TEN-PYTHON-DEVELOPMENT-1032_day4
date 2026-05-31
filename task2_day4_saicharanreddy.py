def tax():
    income = int(input("Enter Income: "))

    if income <= 250000:
        print("Tax = 0")

    elif income <= 500000:
        print("Tax =", (income - 250000) * 5 / 100)

    else:
        print("Tax =", (income - 500000) * 20 / 100 + 12500)

tax()
