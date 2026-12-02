import pytest 
from orders import calculate_total


def test_normal_order():
    assert calculate_total(100, 3) == 300


def test_two_items():
    assert calculate_total(2, 2) == 4


def test_zero_quantity():
    assert calculate_total(200, 0) == 0


def test_negtive_quantity(): 
    with pytest.raises(ValueError): 
        calculate_total(100, -3)


def test_negative_price():
    with pytest.raises(ValueError):
        calculate_total(-100, 3)
        
