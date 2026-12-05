import pytest
from repo.discount import calculate_discount

def test_silver_discount_at_100():
    assert calculate_discount(100, "silver") == 90.0

def test_gold_discount_at_100():
    assert calculate_discount(100, "gold") == 80.0

def test_no_discount_below_100():
    assert calculate_discount(99.99, "silver") == 99.99
    assert calculate_discount(99.99, "gold") == 99.99
