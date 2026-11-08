from flask import Blueprint
link = Blueprint("link", __name__, template_folder="templates", static_folder="static", url_prefix="/links")

from lootloadmin.links import routes