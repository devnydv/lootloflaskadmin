from flask import Blueprint
prod = Blueprint("prod", __name__, template_folder="templates", static_folder="static", url_prefix="/prod_typ")

from lootloadmin.prod_typ import routes