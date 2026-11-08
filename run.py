from lootloadmin import app
from lootloadmin.store import store
from lootloadmin.links import link

app.register_blueprint(store)
app.register_blueprint(link)
if __name__=="__main__":
    app.run(debug=True)