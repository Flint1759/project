import re

import sqlite3

from flask import (
    flash,
    g,
    redirect,
    render_template,
    request,
    session,
)
from flask import current_app as app
from werkzeug.security import check_password_hash, generate_password_hash


from .common import web


def enter(uid):
    session.clear()
    session["uid"] = uid
    return redirect("/dashboard")


@web.route("/register", methods=["GET", "POST"])
def register():
    if g.user:
        return redirect("/dashboard")
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        password = request.form.get("password", "")
        if not re.fullmatch(r"[\w.-]{3,24}", name) or not 8 <= len(password) <= 128:
            flash("Use 3–24 characters for your username and a password of 8 to 128 characters.")
        elif password != request.form.get("confirm"):
            flash("Passwords do not match.")
        else:
            try:
                return enter(
                    app.accounts.create(name, generate_password_hash(password))
                )
            except sqlite3.IntegrityError:
                flash("This username is taken.")
    return render_template("auth.html", new=True)


@web.route("/login", methods=["GET", "POST"])
def login():
    if g.user:
        return redirect("/dashboard")
    if request.method == "POST":
        row = app.accounts.find(request.form.get("name", "").strip())
        if row and check_password_hash(
            row["password"], request.form.get("password", "")
        ):
            return enter(row["id"])
        else:
            flash("Check your username and password.")
    return render_template("auth.html", new=False)


@web.post("/logout")
def logout():
    session.clear()
    return redirect("/")
