from decimal import Decimal
import re
from .constants import SYMBOL_TO_ATOMIC_NUMBER, SYMBOL_TO_NAME
from dataclasses import dataclass

@dataclass
class Isotope:
    element: str
    mass: str
    state: str
    iso: str

def standardize_isotope(isotope: str) -> Isotope:
    isotope = isotope.lower()
    parts = re.split(r'(\d+)', isotope)
    
    for part in parts:
        if '-' in part:
            parts.remove(part)
            first, second = part.split('-')
            parts.append(first)
            parts.append(second)

    # Filter out empty strings and normalize parts, necessary because the first element is an empty string '' if the isotope start with the mass like 54-Mn.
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
    return Isotope(element, mass, state, normalized_isotope)


class Nuclide:
    def __init__(self, isotope: str, activity: Decimal = 0):
        standard_name = standardize_isotope(isotope)
        self.isotope = standard_name.iso
        self.mass_number = int(standard_name.mass)
        self.symbol = standard_name.element
        self.element_name = SYMBOL_TO_NAME[standard_name.element]
        self.atomic_number = int(SYMBOL_TO_ATOMIC_NUMBER[standard_name.element])
        self.state = standard_name.state
        self.activity = activity

    def __repr__(self):
        return f"{self.isotope}: {self.activity} Bq"

    def __sum__(self, other):
        if self.isotope != other.isotope:
            raise ValueError(f"Isotopes do not match: {self.isotope} != {other.isotope}")
        else:
            return Nuclide(isotope=self.isotope, activity= self.activity + other.activity)