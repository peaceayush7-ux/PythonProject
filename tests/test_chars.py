from common_utils import reverse_string, is_palindrome, word_count

def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("Python") == "nohtyP"

def test_is_palindrome():
    assert is_palindrome("radar") == True
    assert is_palindrome("hello") == False

def test_word_count():
    assert word_count("Hello world") == 2
    assert word_count("This is a test") == 4