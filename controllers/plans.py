from flask import g, render_template, redirect, request, abort, flash
from models.catalog import DESCRIPTIONS, RECIPES, FOODS, LABELS, NAMES, SLOTS
from models.menu import customized
from services.delivery import profile_names, diets, price
from services.rules import RULES
from .common import web, number


@web.get("/")
def home():
    return render_template("home.html", picks=[RECIPES[i] for i in (32, 38, 42, 44)])


@web.get("/settings")
def settings():
    return render_template("settings.html")


@web.post("/generate")
def generate():
    f = request.form
    pref = dict(
        goal=f.get("goal"),
        diet=f.get("diet"),
        avoid=f.getlist("avoid"),
        likes=f.getlist("likes"),
        manual=f.get("mode") == "manual",
        budget=bool(f.get("budget")),
        minutes=60,
        target=number("target", 1500, 3200, 2000),
        people=number("people", 1, 8, 1),
    )
    if (
        pref["goal"] not in profile_names
        or pref["diet"] not in diets
        or not set(pref["avoid"] + pref["likes"]) <= FOODS.keys()
    ):
        abort(400)
    try:
        if set(pref["avoid"]) & set(pref["likes"]):
            raise ValueError("The same ingredient cannot be both preferred and excluded.")
        g.planner.generate(pref)
    except ValueError as e:
        flash(str(e))
        return render_template("settings.html", p=pref)
    return redirect("/dashboard")


@web.get("/dashboard")
@web.get("/plan")
def dashboard():
    d = number("day", 0, 6, 0)
    return render_template(
        "plan.html",
        day=d,
        daycost=sum(price(r) for r in g.week.children[d].children) * g.p["people"],
    )


@web.get("/menu")
def menu():
    a = request.args
    day = number("day", 0, 6, 0)
    category = a.get("slot", "")
    q = a.get("q", "").lower().strip()
    result = [
        r
        for r in reversed(RECIPES)
        if (not category or category == str(SLOTS.index(r.slot)))
        and (not a.get("diet") or a["diet"] in r.tags)
        and (not g.ready or not RULES.check(r, g.p))
        and q in (NAMES[r.id] + " " + " ".join(LABELS[k] for k in r.grams)).lower()
    ]
    if a.get("sort") == "price":
        result.sort(key=price)
    if a.get("sort") == "protein":
        result.sort(key=lambda r: -r.nutrients.protein)
    return render_template("menu.html", items=result, day=day, category=category)


@web.get("/dish/<int:i>")
def dish(i):
    if i >= len(RECIPES):
        abort(404)
    size = number("quarter", 2, 8, 4) / 4
    return render_template(
        "dish.html", description=DESCRIPTIONS[i], r=customized(RECIPES[i], size), day=number("day", 0, 6, 0)
    )


@web.post("/change")
def change():
    d = number("day", 0, 6, 0)
    action = request.form.get("action")
    try:
        if action == "undo":
            g.planner.undo()
        elif action == "remove":
            g.planner.remove(d, number("slot", 0, 3))
        elif action == "add":
            g.planner.replace(
                d,
                RECIPES[number("id", 0, len(RECIPES) - 1)],
                number("quarter", 2, 8, 4) / 4,
            )
            if request.form.get("next"):
                for j in list(range(d, 7)) + list(range(d)):
                    if None in g.planner.state["week"][j]:
                        return redirect(
                            f"/menu?day={j}&slot="
                            + str(g.planner.state["week"][j].index(None))
                        )
        else:
            abort(400)
    except ValueError:
        flash("We could not update your plan. Check your food preferences.")
    return redirect(f"/dashboard?day={d}")
