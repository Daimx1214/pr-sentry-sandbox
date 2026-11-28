"""Tiny text utilities (sandbox demo project)."""
import re


def shout(text):
    return text.upper()


def word_count(text):
    return len(text.split())


def slugify2(text):
    return text.lower().replace(" ", "-")
