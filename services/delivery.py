"""Seven daily deliveries, local checkout and a time-driven delivery lifecycle."""

from datetime import datetime, timedelta, timezone
from secrets import token_hex
from copy import deepcopy
from models.catalog import PRICES, NAMES

profile_names = {
    "Balanced": "Balanced",
    "More protein": "High protein",
    "Less prep": "Quick meals",
}
diets = {
    "Any": "No restrictions",
    "Vegetarian": "Vegetarian",
    "Vegan": "Vegan",
    "No dairy listed": "Dairy-free",
}
payments = {"card":"Bank card", "kaspi":"Kaspi QR", "wallet":"Digital wallet"}

zone = timezone(timedelta(hours=5))


def now():
    return datetime.now(zone)


def price(r):
    if r.id is None:
        return 0
    return round(PRICES[r.id] * getattr(r, "size", 1) / 10) * 10


def total(menu, people):
    return sum(price(r) for day in menu.children for r in day.children) * people


class Stage:
    label = "Delivered"
    index = 4

    def advance(self, seconds):
        return self


class TimedStage(Stage):
    def advance(self, seconds):
        if seconds < 30:
            return self
        return self.next_stage().advance(seconds - 30)


class Courier(TimedStage):
    index, label, next_stage = 3, "Out for delivery", Stage


class Packing(TimedStage):
    index, label, next_stage = 2, "Packing your order", Courier


class Cooking(TimedStage):
    index, label, next_stage = 1, "Preparing your meals", Packing


class Accepted(TimedStage):
    index, label, next_stage = 0, "Order received", Cooking


def stage(order, day=0):
    seconds = now().timestamp() - order["times"][day]
   
    if "placed_at" in order:
        duration = min(120, order["times"][day] - order["placed_at"])
        seconds = 120 + seconds * 120 / duration
    return Accepted().advance(seconds)


def place(week, people, address, method, delivery_time, delivery_date):
    current = now()
    day = datetime.strptime(delivery_date, "%Y-%m-%d").date()
    if day < current.date() or day > datetime.max.date() - timedelta(days=6):
        raise ValueError("Invalid delivery date")
    if delivery_time not in {f"{h:02d}:00" for h in range(24)}:
        raise ValueError("Select a whole hour")
    clock = datetime.strptime(delivery_time, "%H:%M").time()
    first = datetime.combine(day, clock, tzinfo=zone)
    if first <= current:
        raise ValueError("Past delivery time")
    times = [(first + timedelta(days=i)).timestamp() for i in range(7)]
    return dict(
        id=token_hex(4).upper(),
        address=deepcopy(address),
        method=method,
        created=current.strftime("%d.%m.%Y · %H:%M"),
        people=people,
        total=total(week, people),
        times=times,
        placed_at=current.timestamp(),
        dates=[
            datetime.fromtimestamp(t, zone).strftime("%d.%m.%Y · %H:%M") for t in times
        ],
        days=[
            dict(
                kcal=round(day.nutrients.kcal),
                meals=[
                    dict(
                        id=r.id, name=NAMES[r.id],
                        size=r.size,
                        kcal=round(r.nutrients.kcal),
                        price=price(r),
                    )
                    for r in day.children
                ],
            )
            for day in week.children
        ],
    )


