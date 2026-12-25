from abc import ABC, abstractmethod
from collections import Counter
from typing import Protocol

from models.catalog import RECIPES, SLOTS
from models.menu import SHARES

from .builder import WeekBuilder
from .rules import RULES
from .strategies import Balanced, Fast, Protein


class Ranker(Protocol):
    def cost(self, r, target): ...


class Generator:
    def __init__(self, strategy: Ranker, rules=RULES):
        self.strategy = strategy
        self.rules = rules

    def generate(self, p, hidden=()):
        builder = WeekBuilder()
        used = Counter()
        previous = set()
        for day in range(7):
            items = []
            for i, slot in enumerate(SLOTS):
                candidates = [
                    r
                    for r in RECIPES
                    if r.id not in hidden
                    and (not p.get("budget") or 16 <= r.id < 32)
                    and r.slot == slot
                    and not self.rules.check(r, p)
                ]
                if not candidates:
                    raise ValueError(
                        "There are not enough matching dishes. Try removing a restriction."
                    )
                target = p["target"] * SHARES[i]

                def score(r, target=target, previous=previous, day=day):
                    cost = (
                        self.strategy.cost(r, target)
                        - 1.2 * len(set(r.grams).intersection(p.get("likes", [])))
                        - 0.28 * (r.id >= 32)
                        + used[r.id] * 1.5
                        + 4 * (r.id in previous)
                    )
                    return (cost, (r.id - day) % 4)

                pick = min(candidates, key=score)
                # Base egg dishes use two eggs. Half servings keep generated counts whole.
                steps = 2 if "egg" in pick.grams else 4
                size = max(
                    0.5, min(2, round(target / pick.nutrients.kcal * steps) / steps)
                )
                items.append([pick.id, size])
                used[pick.id] += 1
            previous = {x[0] for x in items}
            builder.add_day(items)

        return builder.build()


#Factory Method
class PlanCreator(ABC):
    @abstractmethod
    def create_generator(self): ...
    def build(self, profile, hidden=()):
        generator = self.create_generator()
        return generator.generate(profile, hidden=hidden)


class BalancedCreator(PlanCreator):
    def create_generator(self):
        return Generator(Balanced())


class ProteinCreator(PlanCreator):
    def create_generator(self):
        return Generator(Protein())


class QuickCreator(PlanCreator):
    def create_generator(self):
        return Generator(Fast())


CREATORS = {
    "Balanced": BalancedCreator(),
    "More protein": ProteinCreator(),
    "Less prep": QuickCreator(),
}
