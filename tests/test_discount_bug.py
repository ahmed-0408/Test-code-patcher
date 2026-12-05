import pytest
from repo.discount import calculate_discount

def test_silver_discount_at_100():
    # Expect 10% discount for silver customers when price is exactly 100
    assert calculate_discount(100, "silver") == 90

def test_gold_discount_at_100():
    # Expect 20% discount for gold customers when price is exactly 100
    assert calculate_discount(100, "gold") == 80
