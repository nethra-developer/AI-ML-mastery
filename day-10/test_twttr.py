from twttr import shorten

def test_lowercase():
    assert shorten("twitter") == "twttr"
def test_uppercase():
    assert shorten("AEIOU") == ("")
def test_other():
    assert shorten("CS50!") == "CS50!"
