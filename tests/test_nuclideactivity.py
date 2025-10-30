from decimal import Decimal
from nucpy.nuclide import Nuclide
from nucpy.nuclide_activity import NuclideActivity


def test_nuclideactivity_from_values_and_iso_property():
    na = NuclideActivity.from_values("C-14", "3.5")
    assert na.iso == "C-14"
    assert na.activity == Decimal("3.5")
    # ensure nuclide is Nuclide instance
    assert isinstance(na.nuclide, Nuclide)


def test_nuclideactivity_to_nuclide():
    n = Nuclide.from_string("Fe-56")
    na = NuclideActivity.from_values(n, 7)
    assert na.to_nuclide() is n
