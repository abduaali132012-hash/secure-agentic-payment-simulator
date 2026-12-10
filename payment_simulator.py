
from app.core.payment_rules import (
    check_payment,
    DAILY_LIMIT
)

daily_spending = 0

print("===================================")
print(" SECURE AGENTIC PAYMENT SIMULATOR")
print("===================================")

while True:

    merchant = input("\nEnter merchant name: ").strip()

    try:
        amount_input = input(
            "Enter payment amount: $"
        ).strip()

        amount = float(amount_input)

    except ValueError:
        print("ERROR: Please enter a valid number.")
        continue

    result = check_payment(
        merchant,
        amount,
        daily_spending
    )

    if result == "PENDING_APPROVAL":

        print("\nHuman approval is required.")

        decision = input(
            "Approve this payment? (yes/no): "
        ).strip().lower()

        if decision == "yes":
            result = "APPROVED"
        else:
            result = "REJECTED: Human approval denied"

    if result == "APPROVED":
        daily_spending += amount

    print("-----------------------------------")
    print("Merchant:", merchant)
    print("Payment Amount: $", amount)
    print("Payment Decision:", result)
    print("Daily Spending: $", daily_spending)
    print(
        "Remaining Daily Limit: $",
        DAILY_LIMIT - daily_spending
    )
    print("-----------------------------------")

    another = input(
        "Process another payment? (yes/no): "
    ).strip().lower()

    if another != "yes":
        break

print("\nPayment session completed.")
