from src.textkit import shout, word_count


def test_shout():
    assert shout("hi") == "HI"


def test_word_count():
    assert word_count("one two three") == 3
