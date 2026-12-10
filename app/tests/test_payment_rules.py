import pytest

from app.core.payment_rules import (
    APPROVAL_THRESHOLD,
    DAILY_LIMIT,
    MAXIMUM_LIMIT,
    check_payment,
)


@pytest.mark.parametrize("amount", [0, -25, -0.01, float("nan"), float("inf")])
def test_invalid_payment_amount_is_rejected(amount):
    assert check_payment("Amazon", amount, 0) == "REJECTED: Invalid payment amount"


def test_amount_above_maximum_limit_is_rejected():
    assert check_payment("Dell", MAXIMUM_LIMIT + 1, 0) == "REJECTED: Payment exceeds transaction limit"


def test_amount_at_maximum_limit_is_pending_approval():
    assert check_payment("Dell", MAXIMUM_LIMIT, 0) == "PENDING_APPROVAL"


def test_amount_at_approval_threshold_is_approved():
    assert check_payment("Microsoft", APPROVAL_THRESHOLD, 0) == "APPROVED"


def test_amount_just_above_approval_threshold_is_pending_approval():
    assert check_payment("Microsoft", APPROVAL_THRESHOLD + 0.01, 0) == "PENDING_APPROVAL"


def test_daily_spending_limit_exact_boundary_is_approved():
    assert check_payment("Amazon", 150, DAILY_LIMIT - 150) == "APPROVED"


def test_daily_spending_limit_exceeded_is_rejected():
    assert check_payment("Microsoft", 200, 850) == "REJECTED: Daily spending limit exceeded"


@pytest.mark.parametrize("merchant", ["Blocked Corp", "", "   ", None])
def test_unauthorized_or_missing_merchant_is_rejected(merchant):
    assert check_payment(merchant, 50, 0) == "REJECTED: Unauthorized merchant"


def test_valid_payment_with_whitespace_and_case_is_approved():
    assert check_payment("  amazon  ", 100, 200) == "APPROVED"


def test_precedence_max_limit_checked_before_unauthorized_merchant():
    result = check_payment("Blocked Corp", MAXIMUM_LIMIT + 10, 0)
    assert result == "REJECTED: Payment exceeds transaction limit"


def test_precedence_unauthorized_merchant_checked_before_daily_limit():
    result = check_payment("Blocked Corp", 200, DAILY_LIMIT)
    assert result == "REJECTED: Unauthorized merchant"