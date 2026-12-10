from main import is_anagram

def test_is_anagram_one_word_true():
    assert is_anagram("listen", "silent") == True


def test_is_anagram_two_words_true():
    assert is_anagram("Dormitory", "dirty room") == True


def test_is_anagram_one_word_false():
    assert is_anagram("hello", "world") == False


def test_is_anagram_empty_words():
    assert is_anagram("", "") == False


def test_is_anagram_empty_words_with_spaces():
    assert is_anagram(" ", " ") == False


