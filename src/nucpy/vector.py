from decimal import Decimal
from .nuclide import Nuclide


class Vector:
    """Container for nuclides and their activities.

    Internally stores activities in a dict mapping nuclide name (str) -> activity (float).

    Activities are stored as Decimal to prevent rounding errors.
    """

    def __init__(self, data=None, name: str = None):
        """Create a Vector.

        data can be:
        - None (empty Vector)
        - a dict-like mapping nuclide -> activity
        - an iterable of (nuclide, activity) pairs
        """
        self.name = name
        self.activities = {}
        if data is None:
            return

        # dict-like
        try:
            for k, v in dict(data).items():
                k = Nuclide._parse_isotope(k)['iso']
                self.activities[str(k)] = Decimal(v)
        except Exception:
            # iterable of pairs
            for k, v in data:
                self.activities[str(k)] = Decimal(v)

    def set(self, nuclide: str, activity):
        """Set activity for a nuclide (overwrites existing)."""
        self.activities[str(nuclide)] = Decimal(activity)

    def set_name(self, name: str):
        """Set a name for this nuclide vector (overwrites existing)."""
        self.name = name

    def add(self, nuclide: str, activity: Decimal):
        """Add activity to an existing nuclide or create it if missing."""
        key = str(nuclide)
        self.activities[key] = self.activities.get(key, 0.0) + Decimal(activity)

    def remove(self, nuclide):
        """Remove a nuclide; raises KeyError if not present."""
        del self.activities[str(nuclide)]

    def get(self, nuclide, default=0.0) -> Decimal:
        """Get activity for a nuclide or default if missing."""
        return self.activities.get(str(nuclide), default)

    def total_activity(self):
        """Return sum of all activities."""
        return sum(self.activities.values())

    def to_dict(self):
        """Return a shallow copy of the internal activities dict."""
        return dict(self.activities)

    @classmethod
    def from_dict(cls, d):
        """Create a Vector from a dict-like mapping."""
        return cls(d)

    def items(self):
        """Iterator of (nuclide, activity) pairs."""
        return self.activities.items()

    def __len__(self):
        return len(self.activities)

    def __iter__(self):
        """Iterate over nuclide names."""
        return iter(self.activities)

    def __contains__(self, nuclide):
        return str(nuclide) in self.activities

    def __repr__(self):
        return f"Vector({self.activities!r})"