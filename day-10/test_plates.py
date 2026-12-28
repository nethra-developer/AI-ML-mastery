from plates import is_valid

def test_length():
    assert is_valid("A") == False
    assert is_valid("AB") == True
    assert is_valid("Claude") == True
    assert is_valid("ChatGPT") == False 

def test_start():
    assert is_valid("Hi2") == True
    assert is_valid("12") == False
    assert is_valid("N4") == False

def test_numbers():
    assert is_valid("GPT63") == True 
    assert is_valid("Gr1k") == False
    assert is_valid("Grok02") == False

def test_symbols():
    assert is_valid("Kling2") == True
    assert is_valid("Cla de") == False
    assert is_valid("bro2.0") == False