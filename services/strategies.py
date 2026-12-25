from abc import ABC, abstractmethod


class Strategy(ABC):
    @abstractmethod
    def cost(self, r, target): ...


class Balanced(Strategy):
    def cost(self, r, target):
        return abs(r.nutrients.kcal - target) / target


class Protein(Strategy):
    def cost(self, r, target):
        return -100 * r.nutrients.protein / r.nutrients.kcal


class Fast(Strategy):
    def cost(self, r, target):
        return r.minutes / 5


STRATEGIES = {"Balanced": Balanced(), "More protein": Protein(), "Less prep": Fast()}
