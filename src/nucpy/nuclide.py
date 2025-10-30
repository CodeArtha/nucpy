from decimal import Decimal
import re
from .constants import SYMBOL_TO_ATOMIC_NUMBER, SYMBOL_TO_NAME
from dataclasses import dataclass
from typing import Union, Dict


class Nuclide:
    """Immutable-like metadata object for an isotope.

    Can be constructed from an isotope string (parsed) or from explicit
    components using keyword arguments. Use Isotope.from_string(s) as convenience.
    Equality and hashing are based on the normalized iso string.
    """

    __slots__ = ("element", "mass_number", "state", "iso", "element_name", "atomic_number", "_frozen", "charge")

    def __init__(self, isotope: Union[str, None] = None, *, element: Union[str, None] = None, mass_number: Union[int, None] = None, state: Union[str, None] = None, charge: int = 0):
        if isotope is not None:
            parsed = self._parse_isotope(isotope)
            elem_symbol = parsed["element"]
            mass_int = parsed["mass_number"]
            state_str = parsed["state"]
            iso_str = parsed["iso"]
        else:
            if element is None or mass_number is None:
                raise ValueError("Either isotope string or element and mass_number must be provided")
            elem_symbol = element.title()
            mass_int = int(mass_number)
            state_str = state
            iso_str = f"{elem_symbol}-{mass_int}{state_str}"

        # assign attributes (use object.__setattr__ to bypass __setattr__ during init)
        object.__setattr__(self, "element", elem_symbol)
        object.__setattr__(self, "mass_number", mass_int)
        object.__setattr__(self, "state", state_str)
        object.__setattr__(self, "iso", iso_str)
        object.__setattr__(self, "element_name", SYMBOL_TO_NAME.get(elem_symbol, ""))
        object.__setattr__(self, "atomic_number", int(SYMBOL_TO_ATOMIC_NUMBER.get(elem_symbol, 0)))
        object.__setattr__(self, "charge", charge)
        # mark frozen
        object.__setattr__(self, "_frozen", True) # The class needs to be frozen so that it can be used as an immutable index in pandas series and dataframes.

    @classmethod
    def from_string(cls, s: str) -> "Nuclide":
        return cls(s)

    def __setattr__(self, name, value):
        # always allow setting the internal _frozen flag
        if name == "_frozen":
            object.__setattr__(self, name, value)
            return
        if getattr(self, "_frozen", False):
            raise AttributeError("Isotope is immutable")
        object.__setattr__(self, name, value)

    @staticmethod
    def _parse_isotope(isotope: str) -> Dict[str, Union[str, int]]:
        s = isotope.lower()
        parts = re.split(r'(\d+)', s)

        for part in parts[:]:
            if '-' in part:
                parts.remove(part)
                first, second = part.split('-')
                parts.append(first)
                parts.append(second)

        parts = [part for part in parts if part]

        element = mass = state = ''

        for part in parts:
            if part.isdigit():
                mass = part
            elif len(part) == 1 and (part == 'm' or part == '+' or part == '*'):
                state = part
            elif len(part) == 3:
                if part[-1] == 'm' or part[-1] == '+' or part[-1] == '*':
                    state = part[-1]
                    element = part[:-1]
                elif part[0] == 'm' or part[0] == '+' or part[0] == '*':
                    state = part[0]
                    element = part[1:]
            else:
                element = part.replace('-', '')

        normalized_isotope = f"{element.title()}-{mass}{state}"
        return {
            "element": element.title(),
            "mass_number": int(mass),
            "state": state,
            "iso": normalized_isotope,
        }

    def to_dict(self) -> Dict[str, Union[str, int]]:
        return {
            "element": self.element,
            "mass_number": self.mass_number,
            "state": self.state,
            "iso": self.iso,
            "element_name": self.element_name,
            "atomic_number": self.atomic_number,
        }
    
    def get_protons(self) -> int:
        return self.atomic_number
    
    def get_neutrons(self) -> int:
        return self.mass_number - self.atomic_number
    
    def get_charge(self) -> int:
        return self.charge
    
    def get_electrons(self) -> int:
        return self.atomic_number - self.charge

    def __repr__(self) -> str:
        return f"Isotope({self.iso})"

    def __eq__(self, other) -> bool:
        if isinstance(other, Nuclide):
            return self.iso == other.iso
        if isinstance(other, str):
            try:
                return self.iso == Nuclide.from_string(other).iso
            except Exception:
                return False
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self.iso)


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

    # keep compatibility method name
    def to_nuclide(self) -> Nuclide:
        return self.to_nuclide()