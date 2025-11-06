# Usage Example of nucpy library

## Basic nuclide metadata end vector creation
from decimal import Decimal
from nucpy.nuclide import Nuclide
from nucpy.vector import Vector

# start empty, set and add activities
vec = Vector()
vec.set("U-235", 1.23e3)        # stores as Decimal
vec.add("U-235", 250)           # adds to existing
vec.add("U-238", "500")         # creates new entry

# membership, remove, and length
print("U-235" in vec)           # -> True
print(len(vec))                 # -> 2
vec.remove("U-238")

# iterate and print activities (Decimal values)
for iso, act in vec.items():
    print(iso, act)             # e.g. "U-235 Decimal('1480')"

# round-trip via dict
d = vec.to_dict()
v2 = Vector.from_dict(d)
assert v2.get("U-235") == vec.get("U-235")