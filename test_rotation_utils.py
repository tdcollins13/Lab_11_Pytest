"""
File Name: test_rotation_utils.py
Author: Tyler D. Collins
Date: 4/3/2026

Purpose: The goal of this program is to demonstrate the fundamentals of unit
testing using the pytest library. To do so, this program is written to verify 
the adjust_rotation function from rotation_utils.py is working correctly.
"""

import pytest
from rotation_utils import adjust_rotation

# adjust_rotation unit tests
def test_adjust_rotation_with_positive_input():
    assert adjust_rotation(100) == 100
    assert adjust_rotation(460) == 100
    assert adjust_rotation(820) == 100

def test_adjust_rotation_with_negative_input():
    assert adjust_rotation(-100) == 260
    assert adjust_rotation(-460) == 260
    assert adjust_rotation(-820) == 260

def test_adjust_rotation_with_string_input():
    with pytest.raises(TypeError):
        adjust_rotation("abc")

def test_adjust_rotation_with_edge_case_input():
    assert adjust_rotation(0) == 0
    assert adjust_rotation(360) == 0
    assert adjust_rotation(720) == 0

def test_adjust_rotation_with_float_input():
    assert adjust_rotation(460.0) == 100.0
    assert adjust_rotation(100.5) == 100.5
    assert adjust_rotation(-45.5) == 314.5

def test_adjust_rotation_with_no_input():
    with pytest.raises(TypeError):
        adjust_rotation()