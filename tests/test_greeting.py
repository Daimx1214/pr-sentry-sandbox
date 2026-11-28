from src.greeting import greet


def test_greet():
    assert greet("World") == "Hello, World!"
