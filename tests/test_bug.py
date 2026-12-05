import pytest
from repo.discount import calculate_discount

def test_silver_discount_at_boundary():
    # Expect discount applied when price is exactly 100 according to bug description
    assert calculate_discount(100, "silver") == 90

def test_gold_discount_at_boundary():
    assert calculate_discount(100, "gold") == 80

def test_no_discount_below_boundary():
    assert calculate_discount(99, "silver") == 99
    assert calculate_discount(99, "gold") == 99
