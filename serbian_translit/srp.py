"""Serbian (`srp`) script conversion, Cyrillic ↔ Latin."""

from __future__ import annotations

import unicodedata

from .table import SRP_CYR_TO_LAT, SRP_LAT_TO_CYR


def to_cyr(text: str) -> str:
    """Serbian Latin → Cyrillic."""
    return SRP_LAT_TO_CYR.apply(text)


def to_lat(text: str) -> str:
    """Serbian Cyrillic → Latin."""
    return SRP_CYR_TO_LAT.apply(text)


def to_lat_for_speech(text: str) -> str:
    """Convert Serbian Cyrillic everywhere, including quotes and links, for speech comparison."""
    normalized = unicodedata.normalize("NFC", text)
    rendered = "".join(_speech_part(part) for part in SRP_CYR_TO_LAT.word_split_re.split(normalized))
    return unicodedata.normalize("NFC", rendered)


def _speech_part(part: str) -> str:
    letters = SRP_CYR_TO_LAT.letters
    uppercase = part.isupper()
    result = []
    for char in unicodedata.normalize("NFD", part):
        key = char.lower()
        latin = letters.singles.get(key) or letters.digraphs.get(key)
        if latin is None:
            result.append(char)
        elif char.isupper():
            result.append(latin.upper() if uppercase else latin.capitalize())
        else:
            result.append(latin)
    return "".join(result)
