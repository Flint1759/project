from models.catalog import RECIPES, SLOTS


#Builder
class WeekBuilder:
    def __init__(self):
        self._days = []

    def add_day(self, items):
        if [RECIPES[x[0]].slot for x in items] != list(SLOTS):
            raise ValueError("Incomplete day")
        self._days.append(items)
        return self

    def build(self):
        if len(self._days) != 7:
            raise ValueError("Incomplete week")
        return self._days
