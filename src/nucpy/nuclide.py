from decimal import Decimal
import re
from .constants import SYMBOL_TO_ATOMIC_NUMBER, SYMBOL_TO_NAME
from dataclasses import dataclass
from typing import Union, Dict


class Isotope:
    """Immutable-like metadata object for an isotope.

    Can be constructed from an isotope string (parsed) or from explicit
    components using keyword arguments. Use Isotope.from_string(s) as convenience.
    Equality and hashing are based on the normalized iso string.
    """

    __slots__ = ("element", "mass_number", "state", "iso", "element_name", "atomic_number")

    def __init__(self, isotope: Union[str, None] = None, *, element: Union[str, None] = None, mass_number: Union[int, None] = None, state: str = ""):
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

        # assign attributes (treat object as effectively immutable; don't provide setters)
        self.element = elem_symbol
        self.mass_number = mass_int
        self.state = state_str
        self.iso = iso_str
        self.element_name = SYMBOL_TO_NAME.get(elem_symbol, "")
        self.atomic_number = int(SYMBOL_TO_ATOMIC_NUMBER.get(elem_symbol, 0))

    @classmethod
    def from_string(cls, s: str) -> "Isotope":
        return cls(s)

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

    def __repr__(self) -> str:
        return f"Isotope({self.iso})"

    def __eq__(self, other) -> bool:
        if isinstance(other, Isotope):
            return self.iso == other.iso
        if isinstance(other, str):
            try:
                return self.iso == Isotope.from_string(other).iso
            except Exception:
                return False
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self.iso)


@dataclass
class NuclideActivity:
    """Pairing of isotope metadata and activity value.

    Use this to represent a single value in a Vector. The Isotope held here
    contains the metadata (element name, atomic number, mass number, etc.)
    and activity is a Decimal.
    """
    isotope: Isotope
    activity: Decimal

    @classmethod
    def from_values(cls, isotope: Union[str, Isotope], activity: Union[Decimal, int, float, str]):
        act = activity if isinstance(activity, Decimal) else Decimal(activity)
        iso_meta = isotope if isinstance(isotope, Isotope) else Isotope.from_string(isotope)
        return cls(isotope=iso_meta, activity=act)

    @property
    def iso(self) -> str:
        return self.isotope.iso

    def to_isotope(self) -> Isotope:
        return self.isotope

    # keep compatibility method name
    def to_nuclide(self) -> Isotope:
        return self.to_isotope()