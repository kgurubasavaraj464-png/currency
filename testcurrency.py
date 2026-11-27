
from currency import inr_to_usd, usd_to_inr

# INR to USD test cases

def test_inr_to_usd_basic():
    assert inr_to_usd(980) == 10

def test_inr_to_usd_large():
    assert inr_to_usd(9800) == 100

def test_inr_to_usd_small():
    assert inr_to_usd(98) == 1

def test_inr_to_usd_decimal():
    assert round(inr_to_usd(500), 2) == 5.10


# USD to INR test cases

def test_usd_to_inr_basic():
    assert usd_to_inr(10) == 980

def test_usd_to_inr_large():
    assert usd_to_inr(100) == 9800

def test_usd_to_inr_small():
    assert usd_to_inr(1) == 98

def test_usd_to_inr_decimal():
    assert usd_to_inr(5.5) == 539
