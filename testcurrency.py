
from currency import inr_to_usd

def test_basic_conversion():
    assert inr_to_usd(980) == 10

def test_large_amount():
    assert inr_to_usd(9800) == 100

def test_small_amount():
    assert inr_to_usd(98) == 1

def test_decimal_conversion():
    assert round(inr_to_usd(500), 2) == 5.10
