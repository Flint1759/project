from models.menu import decode


#Observer
class Events:
    def __init__(self):
        self.listeners = []

    def subscribe(self, fn):
        self.listeners.append(fn)

    def publish(self, state, message):
        for fn in self.listeners:
            fn(state, message)


def history(state, message):
    state["history"] = ([message] + state["history"])[:5]


def refresh_statistics(state, message):
    week = decode(state["week"])
    state["stats"] = {
        "count": sum(m.id is not None for d in week.children for m in d.children),
        "average": round(week.nutrients.kcal / 7),
    }


def notify(state, message):
    state["notice"] = message


def create_events():
    events = Events()
    for listener in (refresh_statistics, notify, history):
        events.subscribe(listener)
    return events
