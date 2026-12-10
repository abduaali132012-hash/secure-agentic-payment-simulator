
from app.core.payment_rules import check_payment

# Test 1: $350 payment, below maximum and within daily limit
result1 = check_payment("Amazon", 350, 0)
print("Test 1 - $350 payment:", result1)

# Test 2: $500 payment, exactly at maximum
result2 = check_payment("Dell", 500, 0)
print("Test 2 - $500 payment:", result2)

# Test 3: $500 payment would exceed daily limit
result3 = check_payment("Microsoft", 500, 600)
print("Test 3 - $500 with $600 already spent:", result3)
