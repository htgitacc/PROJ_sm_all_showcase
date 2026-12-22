import pytest

from modell import cimkek, szimulacio
from modell.nyelvtan import nevelo


@pytest.mark.parametrize(
    "szam, vart",
    [(1, "az"), (2, "a"), (3, "a"), (5, "az"), (10, "a"), (15, "a"), (50, "az"), (100, "a"), (500, "az"), (1000, "az")],
)
def test_a_nevelo_a_szam_kiejtesehez_igazodik(szam, vart):
    assert nevelo(szam) == vart


def test_a_vallalasi_dontes_magyarul_irja_a_szamokat():
    allas = szimulacio.indit()
    dontes = allas.dontes
    assert f"a {allas.iteracio_id}. iterációra" in dontes.cim
    assert "a(z)" not in dontes.cim
    keret = szimulacio._keret(allas)
    assert f"**{cimkek.szam(keret)} elem**" in dontes.magyarazat
