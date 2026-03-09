from calculator import add

def test_add():
    if add(1, 2) != 3:
        raise AssertionError("Expected add(1, 2) to be 3")
    if add(5, 0) != 5:
        raise AssertionError("Expected add(5, 0) to be 5")
    if add(-1, -2) != -3:
        raise AssertionError("Expected add(-1, -2) to be -3")