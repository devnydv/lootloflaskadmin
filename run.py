from lootloadmin import app
from lootloadmin.store import store
from lootloadmin.links import link
from lootloadmin.prod_typ import prod

app.register_blueprint(store)
app.register_blueprint(link)
app.register_blueprint(prod)
if __name__=="__main__":
    app.run(debug=True)