"""Load the handbook."""


def load_pages(path):
    """Return the handbook as a list of page texts."""
    with open(path, encoding="utf-8") as file:
        return file.read().split("\f")
