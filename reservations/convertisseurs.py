class ReferenceConverter:
    """Une référence : trois lettres majuscules, un tiret, quatre chiffres."""

    regex = "[A-Z]{3}-[0-9]{4}"

    def to_python(self, value):
        return value

    def to_url(self, value):
        return value
