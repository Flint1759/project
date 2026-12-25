"""A command keeps one reversible plan snapshot."""

from abc import ABC, abstractmethod
from copy import deepcopy
from dataclasses import dataclass


from models.menu import DAYS, SLOTS


class Command(ABC):
    #Template Method
    @abstractmethod
    def apply(self, state): ...

    def execute(self, state):
        state["undo"] = deepcopy({k: state[k] for k in ("profile", "week")})
        return self.apply(state)

    @staticmethod
    def undo(state):
        if not state.get("undo"):
            raise ValueError("No previous plan")
        state.update(state["undo"])
        state["undo"] = None
        return "Restored previous plan"


@dataclass
class GenerateWeek(Command):
    profile: dict
    rows: list

    def apply(self, state):
        state.update(
            profile=self.profile,
            week=self.rows,
        )
        return "Created a " + self.profile["goal"].lower() + " week"


@dataclass
class AddMeal(Command):
    day: int
    recipe: object
    record: list

    def apply(self, state):
        index = SLOTS.index(self.recipe.slot)
        state["week"][self.day][index] = self.record
        return DAYS[self.day] + " · " + self.recipe.name


@dataclass
class RemoveMeal(Command):
    day: int
    index: int

    def apply(self, state):
        if state["week"][self.day][self.index] is None:
            raise ValueError("Already empty")
        state["week"][self.day][self.index] = None
        return DAYS[self.day] + " · Removed " + SLOTS[self.index].lower()
