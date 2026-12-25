from flask import g, request, redirect, render_template, flash, abort, jsonify
from .common import web, number, persist
from services.delivery import payments, place, stage, now


@web.route("/checkout", methods=["GET", "POST"])
def checkout():
    if g.state["stats"]["count"] != 28:
        flash("Choose all 28 meals before checking out.")
        return redirect("/dashboard")
    if request.method == "POST":
        if number("revision", 0, 2**62) != g.user["revision"]:
            flash("Your order has changed. Please review the total.")
            return redirect("/checkout")
        f = request.form
        method = f.get("payment")
        if method not in payments or f.get("payment_confirmation") != method.upper()+"-CONFIRMED":
            flash("Please review and confirm your payment method.")
            return redirect("/checkout")
        delivery_time = f.get("delivery_time", "")
        addr = {
            k: f.get(k, "").strip()[:150] for k in ("street", "details", "lat", "lon")
        }
        try:
            if (
                not 43.14 <= float(addr["lat"]) <= 43.36
                or not 76.76 <= float(addr["lon"]) <= 77.09
            ):
                raise ValueError()
            if (
                len(addr["street"]) < 4
                or method not in payments
            ):
                raise ValueError()
        except ValueError:
            flash("Enter a street and house number and choose a point inside the Almaty delivery area.")
            return render_template("checkout.html", a=addr)
        try:
            order = place(g.week, g.p["people"], addr, method, delivery_time, f.get("delivery_date", ""))
        except ValueError:
            flash("That delivery time has passed or is invalid. Choose a future time in Almaty.")
            return render_template("checkout.html", a=addr)
        g.state.setdefault("orders", []).insert(0, order)
        g.state["address"] = addr
        persist(g.state)
        return redirect("/orders/" + order["id"] + "/success")
    return render_template("checkout.html", a=g.state.get("address", {}))


@web.get("/orders")
def orders():
    return render_template("orders.html")


def find(key):
    item = next((o for o in g.orders if o["id"] == key), None)
    if not item:
        abort(404)
    return item


@web.get("/orders/<key>/success")
def success(key):
    return render_template("success.html", o=find(key))


@web.get("/orders/<key>")
def track(key):
    o = find(key)
    d = number(
        "day",
        0,
        6,
        max(i for i, t in enumerate(o["times"]) if i == 0 or t <= now().timestamp()),
    )
    return render_template("track.html", o=o, day=d, status=stage(o, d))


@web.get("/orders/<key>/status")
def status(key):
    o = find(key)
    d = number("day", 0, 6, 0)
    index = stage(o, d).index
    return jsonify(index=index, scheduled=index == 0 and o["times"][d] > now().timestamp())


