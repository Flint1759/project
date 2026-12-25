#Chain of Responsibility
class Rule:
    def __init__(self, next_rule=None):
        self.next = next_rule

    def check(self, r, p):
        failure = self.reject(r, p)
        if failure:
            return failure
        if self.next:
            return self.next.check(r, p)


class DietRule(Rule):
    def reject(self, r, p):
        if p["diet"] != "Any" and p["diet"] not in r.tags:
            return "This meal does not match your diet"


class IngredientRule(Rule):
    def reject(self, r, p):
        hits = set(r.grams).intersection(p["avoid"])
        if hits:
            return "Excluded ingredient · " + ", ".join(sorted(hits))


class TimeRule(Rule):
    def reject(self, r, p):
        if r.minutes > p["minutes"]:
            return "Over your time limit"


RULES = DietRule(IngredientRule(TimeRule()))
