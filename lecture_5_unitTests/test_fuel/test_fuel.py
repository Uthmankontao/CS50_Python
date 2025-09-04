from fuel import gauge

def test_percentage():
    assert gauge(int((3/4)*100)) == "75%"
    assert gauge(int((1/4)*100)) == "25%"

def test_empty():
    assert gauge(int((0/4)*100)) == "E"
    assert gauge(int((0/2)*100)) == "E"
    assert gauge(int((0)*100))== "E"


def test_full():
    assert gauge(int((4/4)*100)) == "F"
    assert gauge(int((1/1)*100)) == "F"