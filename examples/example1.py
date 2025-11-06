# Usage Example of nucpy library

## Basic nuclide metadata end vector creation

from decimal import Decimal
from nucpy.nuclide import Nuclide
from nucpy.vector import Vector

# create Nuclide (normalizes string like "tc99m" -> "Tc-99m")
n = Nuclide.from_string("tc99m")
print(n.iso)             # -> "Tc-99m"
print(n.element)         # -> "Tc"
print(n.mass_number)     # -> 99
print(n.atomic_number)   # -> (Z for Tc)
print(n.get_protons())   # -> atomic number
print(n.get_neutrons())  # -> mass_number - atomic_number

# create a Vector from a dict-like mapping (keys are isotope strings)
v = Vector({"Co-60": "1e6", "Cs-137": Decimal("2.5e5")}, name="sample1")
print(v.name)                    # -> "sample1"
print(v.get("Co-60"))            # -> Decimal('1000000')
print(v.total_activity())        # -> Decimal('1250000')
print(dict(v.items()))           # -> {'Co-60': Decimal('1000000'), 'Cs-137': Decimal('250000')}