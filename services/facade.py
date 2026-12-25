from copy import deepcopy

from models.menu import customized

from .commands import AddMeal, Command, GenerateWeek, RemoveMeal
from .events import refresh_statistics
from .generators import CREATORS
from .rules import RULES


def fresh():
    p = dict(
        target=2000,
        diet="Any",
        minutes=20,
        avoid=[],
        goal="Balanced",
        people=1,
    )
    state = dict(
        profile=p,
        week=CREATORS[p["goal"]].build(p),
        history=[],
        undo=None,
        notice="",
    )
    refresh_statistics(state, "")
    return state


class PlannerFacade:
    """One application boundary for validation, planning, statistics and persistence."""

    def __init__(self, state, events, save):
        self.state = state
        self.events = events
        self.save = save

    def _run(self, operation):
        updated = deepcopy(self.state)
        message = operation(updated)
        self.events.publish(updated, message)
        if not self.state.get("ready", True):
            updated.update(ready=True, undo=None)
        self.save(updated)
        self.state = updated
        return updated["notice"]

    def generate(self, profile, hidden=()):
        creator = CREATORS[profile["goal"]]
        rows = (
            [[None] * 4 for _ in range(7)]
            if profile.get("manual")
            else creator.build(profile, hidden)
        )
        return self._run(GenerateWeek(profile, rows).execute)

    def replace(self, day, recipe, size):
        meal = customized(recipe, size)
        reason = RULES.check(meal, self.state["profile"])
        if reason:
            raise ValueError(reason + ". Review your preferences first.")
        record = [recipe.id, size]
        return self._run(AddMeal(day, recipe, record).execute)

    def remove(self, day, slot):
        return self._run(RemoveMeal(day, slot).execute)

    def undo(self):
        return self._run(Command.undo)
