import pytest

from rhairy_blind75.product_except_self import product_except_self


def test_product_except_self():
    assert product_except_self(nums=[1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self(nums=[-1, 0, 1, 2, 3]) == [0, -6, 0, 0, 0]
