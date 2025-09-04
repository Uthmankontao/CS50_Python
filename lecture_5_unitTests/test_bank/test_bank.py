from bank import value

def test_hello():
    assert value("hello") == 0
    assert value("Hello") == 0
    assert value("HELLO") == 0
    assert value("Mulg Hello") == 0
    assert value("Je dois tester toutes sortes de Hello ?") == 0

def test_gain():
    assert value("hunter") == 20
    assert value('Hulk') == 20

def test_other():
    assert value("google") == 100


