from decimal import Decimal
import pytest
from nucpy.vector import Vector
from nucpy.nuclide import Nuclide


def test_vector_init_from_dict_and_total_and_len():
    data = {"Fe-56": "10.5", "C-14": 2}
    v = Vector(data)
    assert len(v) == 2
    assert v.get("Fe-56") == Decimal("10.5")
    assert v.get("C-14") == Decimal(2)
    assert v.total_activity() == Decimal("12.5")


def test_set_add_remove_contains():
    v = Vector()
    v.set("U-235", "5.0")
    assert "U-235" in v
    v.add("U-235", "3.0")
    assert v.get("U-235") == Decimal("8.0")
    v.set_name("myvec")
    assert v.name == "myvec"
    v.remove("U-235")
    assert "U-235" not in v


def test_from_dict_and_to_dict():
    d = {"H-1": 1, "He-4": "2.0"}
    v = Vector.from_dict(d)
    assert set(v.items()) == set({"H-1": Decimal(1), "He-4": Decimal("2.0")}.items())
    assert v.to_dict() == {"H-1": Decimal(1), "He-4": Decimal("2.0")}


def test_iter_and_repr():
    v = Vector({"C-14": "1.0"})
    keys = list(iter(v))
    assert keys == ["C-14"]
    r = repr(v)
    assert "Vector(" in r
