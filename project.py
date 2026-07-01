def calculate_due_amount(bill_amount, cash_paid):
    return cash_paid - bill_amount

bill = 632
paid = 800

result = calculate_due_amount(bill, paid)

print("Total Bill: $", bill)
print("Cash Paid: $", paid)
print("Amount to be returned: $", result)