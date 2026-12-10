import math

MAXIMUM_LIMIT = 500
DAILY_LIMIT = 1000
APPROVAL_THRESHOLD = 300

AUTHORIZED_MERCHANTS = frozenset({
    "amazon",
    "dell",
    "microsoft",
})

DECISION_APPROVED = "APPROVED"
DECISION_PENDING_APPROVAL = "PENDING_APPROVAL"
REJECT_INVALID_AMOUNT = "REJECTED: Invalid payment amount"
REJECT_MAX_LIMIT = "REJECTED: Payment exceeds transaction limit"
REJECT_UNAUTHORIZED_MERCHANT = "REJECTED: Unauthorized merchant"
REJECT_DAILY_LIMIT = "REJECTED: Daily spending limit exceeded"


def _is_valid_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def check_payment(merchant: str, amount: float, daily_spending: float) -> str:
    if not _is_valid_number(amount) or amount <= 0:
        return REJECT_INVALID_AMOUNT

    if not _is_valid_number(daily_spending) or daily_spending < 0:
        return REJECT_DAILY_LIMIT

    if amount > MAXIMUM_LIMIT:
        return REJECT_MAX_LIMIT

    normalized_merchant = merchant.strip().lower() if isinstance(merchant, str) else ""
    if normalized_merchant not in AUTHORIZED_MERCHANTS:
        return REJECT_UNAUTHORIZED_MERCHANT

    if daily_spending + amount > DAILY_LIMIT:
        return REJECT_DAILY_LIMIT

    if amount > APPROVAL_THRESHOLD:
        return DECISION_PENDING_APPROVAL

    return DECISION_APPROVED