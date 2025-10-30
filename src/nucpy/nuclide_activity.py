from dataclasses import dataclass
from decimal import Decimal
from typing import Union
from .nuclide import Nuclide

@dataclass
class NuclideActivity:
    """Pairing of isotope metadata and activity value.

    Use this to represent a single value in a Vector. The Nuclide held here
    contains the metadata (element name, atomic number, mass number, etc.)
    and activity is a Decimal.
    """
    nuclide: Nuclide
    activity: Decimal

    @classmethod
    def from_values(cls, nuclide: Union[str, Nuclide], activity: Union[Decimal, int, float, str]):
        act = activity if isinstance(activity, Decimal) else Decimal(activity)
        iso_meta = nuclide if isinstance(nuclide, Nuclide) else Nuclide.from_string(nuclide)
        return cls(nuclide=iso_meta, activity=act)

    @property
    def iso(self) -> str:
        return self.nuclide.iso

    def to_nuclide(self) -> Nuclide:
        return self.nuclide