import pytest
from twttr import shorten

def test_number():
    assert shorten("6") == "6"
    assert shorten("-6") == "-6"
    assert shorten("0") == "0"


def test_word():
    assert shorten("Silver") == f"Slvr"
    assert shorten("What's your name") == f"Wht's yr nm"
    assert shorten("Ousmane") == f"smn"
    assert shorten("MALI") == f"ML"
    assert shorten("AmADoRIAuLOuIPasE") == f"mDRLPs"
    