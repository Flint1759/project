from flask import Blueprint

web = Blueprint("web", __name__)
from . import common, accounts, plans, orders
