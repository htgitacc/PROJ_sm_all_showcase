"""Magyar nyelvtani segédek a számot tartalmazó mondatokhoz.

Külön modul, hogy a futó szolgáltatás a már betöltött modulok mellett is frissen töltse be.
"""

from __future__ import annotations


def nevelo(szam: int) -> str:
    """A szám elé illő határozott névelő: „a 3.”, de „az 1.” és „az 5.” (egy, öt, ötven, ezer)."""
    jegyek = str(szam)
    if jegyek.startswith("5") or szam == 1 or (len(jegyek) == 4 and jegyek.startswith("1")):
        return "az"
    return "a"
