import json, secrets
from flask import current_app as app, g, request, session, abort, redirect, flash
from models.catalog import LABELS, NAMES, SLOTS
from models.menu import decode
from models.repository import Conflict
from services.facade import PlannerFacade
from services.rules import RULES
from services.delivery import price, total, profile_names, diets, payments, stage, now
from .routes import web


def persist(data):
    app.accounts.save(g.user["id"], data, g.user["revision"])


@web.app_errorhandler(Conflict)
def conflict(e):
    flash("Your plan has changed. Please review your order.")
    return redirect("/dashboard")


@web.before_request
def load():
    if request.method == "POST" and (
        not session.get("token") or request.form.get("csrf") != session["token"]
    ):
        abort(400, "Refresh the page and try again.")
    session.setdefault("token", secrets.token_urlsafe())
    g.user = app.accounts.load(session.get("uid"))
    if not g.user and request.endpoint not in {
        "web.home",
        "web.menu",
        "web.dish",
        "web.login",
        "web.register",
    }:
        return redirect("/login")
    g.state = json.loads(g.user["data"]) if g.user else {}
    g.ready = g.state.get("ready", False)
    if (
        g.user
        and not g.ready
        and request.endpoint
        not in {
            "web.settings",
            "web.generate",
            "web.home",
            "web.menu",
            "web.dish",
            "web.logout",
        }
    ):
        return redirect("/settings")
    g.p = g.state.get("profile", {})
    g.week = decode(g.state["week"]) if g.user else None
    g.orders = g.state.get("orders", [])
    if g.user:
        g.planner = PlannerFacade(g.state, app.events, persist)


@web.context_processor
def common():
    return dict(
        p=g.p,
        state=g.state,
        week=g.week,
        names=NAMES,
        labels=LABELS,
        slots=["Breakfast", "Lunch", "Dinner", "Snack"],
        slot=lambda r: SLOTS.index(r.slot),
        price=price,
        total=total,
        fmt=lambda v: f"{v:,}".replace(",", " ") + " ₸",
        goals=profile_names,
        diets=diets,
        payments=payments,
        stage=stage,
        now=now(),
        compatible=lambda r: not g.ready or not RULES.check(r, g.p),
        portions=[i / 4 for i in range(2, 9)],
    )


def number(key, lo, hi, default=-1):
    try:
        n = int(request.values.get(key, default))
    except ValueError:
        abort(400)
    if not lo <= n <= hi:
        abort(400)
    return n


@web.app_template_filter("foodname")
def foodname(key):
    return LABELS[key]
