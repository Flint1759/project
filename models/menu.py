from collections import Counter
from dataclasses import dataclass

from .catalog import RECIPES, SLOTS, total

DAYS = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()
DIETS = ["Any", "Vegetarian", "Vegan", "No dairy listed"]
SHARES = (0.25, 0.30, 0.33, 0.12)


@dataclass
class Portion:
    base: object
    size: float

    def __getattr__(self, key):
        return getattr(self.base, key)

    @property
    def grams(self):
        return {k: g * self.size for k, g in self.base.grams.items()}

    @property
    def nutrients(self):
        return self.base.nutrients.scale(self.size)



@dataclass
class Menu:
    children: list

    @property
    def incomplete(self):
        return any(getattr(x, "incomplete", False) for x in self.children)

    @property
    def nutrients(self):
        return total(x.nutrients for x in self.children)

    @property
    def grams(self):
        items = Counter()
        for child in self.children:
            items.update(child.grams)
        return dict(sorted(items.items()))


@dataclass
class EmptyMeal:
    slot: str
    id = None
    grams = None
    name = "Empty"
    size = 0
    nutrients = total([])

    def __post_init__(self):
        self.grams = {}


customized = Portion


def decode(rows, catalog=None):
    if catalog is None:
        catalog = RECIPES
    days = []
    for row in rows:
        meals = []
        for i, record in enumerate(row):
            if record is None:
                meals.append(EmptyMeal(SLOTS[i]))
            else:
                index, size = record
                meals.append(customized(catalog[index], size))
        days.append(Menu(meals))
    return Menu(days)
