import pytest
from decimal import Decimal
from nucpy.nuclide import Nuclide


def test_from_string_and_normalization():
    n1 = Nuclide.from_string("fe-56")
    assert n1.element == "Fe"
    assert n1.mass_number == 56
    assert n1.iso == "Fe-56"
    assert n1.atomic_number == 26
    assert n1.element_name == "iron"

    # case insensitivity / different input forms
    n2 = Nuclide.from_string("Fe56")
    assert n1 == n2
    assert n2 == "Fe-56"


def test_constructor_with_keywords_and_charge_and_counts():
    n = Nuclide(element="C", mass_number=14, charge=2)
    assert n.get_protons() == 6
    assert n.get_neutrons() == 8
    assert n.get_charge() == 2
    assert n.get_electrons() == 4


def test_immutable_attributes():
    n = Nuclide.from_string("U235")
    with pytest.raises(AttributeError):
        n.element = "X"


def test_invalid_string_raises_valueerror():
    # missing mass number should raise (int conversion of mass will fail)
    with pytest.raises(ValueError):
        Nuclide.from_string("Fe")
