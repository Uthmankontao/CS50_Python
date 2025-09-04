from plates import is_valid


def test_valid_plates():
    assert is_valid("CS50") == True
    assert is_valid("Kontao") == True
    assert is_valid("ML223") == True
    

def test_invalid_plates():
    assert is_valid("CS05") == False
    assert is_valid("C") == False
    assert is_valid("OusmaneKONTAO") == False
    assert is_valid("CS50P") == False
    assert is_valid("PI3.14") == False
    assert is_valid("12452M") == False

