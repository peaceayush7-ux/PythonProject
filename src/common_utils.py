def reverse_string(text):
    """Reverses the input string."""
    return text[::-1]
def is_palindrome(word):
    """Checks if the input word is a palindrome."""
    return word == word[::-1]
def word_count(sentence):
    """Counts the number of words in a sentence."""
    return len(sentence.split())