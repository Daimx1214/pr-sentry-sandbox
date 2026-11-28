from src.textkit import shout, word_count


def test_shout():
    assert shout("hi") == "HI"


def test_word_count():
    assert word_count("one two three") == 3


def test_slugify():
    from src.textkit import slugify
    assert slugify("Hello, World!") == "hello-world"
