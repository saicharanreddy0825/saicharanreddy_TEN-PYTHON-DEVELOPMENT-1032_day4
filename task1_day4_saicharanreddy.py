def emi():
    amount = float(input("Enter Loan Amount: "))
    rate = float(input("Enter Interest Rate: "))
    months = int(input("Enter Months: "))

    rate = rate / 1200

    emi = (amount * rate * (1 + rate) ** months) / ((1 + rate) ** months - 1)

    print("EMI =", round(emi))

emi()
