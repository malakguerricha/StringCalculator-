from string_calculator import Add

def test_empty_returns_0():
    assert Add("") == 0

def test_single_number():
    assert Add("1") == 1

def test_two_numbers():
    assert Add("1,2") == 3