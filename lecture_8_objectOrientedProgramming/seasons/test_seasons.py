from seasons import convert



def test_valide_date():
    
    assert convert("2001-05-21") == 12710880
    assert convert("2003-03-19") == 11750400
    

def test_non_validedate():
    assert convert("2016-05-20") != 0
    assert convert("2004-6-10") != "12710880"

def test_NONE():
    assert convert("January 1, 1999") == "Invalid date"
    assert convert("20215-05-20") == "Invalid date"