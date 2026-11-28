"""Tiny text utilities (sandbox demo project)."""
import re


def shout(text):
    return text.upper()


def word_count(text):
    return len(text.split())


def slugify(text):
    """Lowercase, replace runs of non-alphanumerics with single dashes."""
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower())
    return slug.strip("-")
