from flask import Flask,redirect,request,render_template,g, url_for
import sqlite3
from datetime import datetime
from init_db import init_db

app = Flask(__name__)
DATABASE = "error_log.db"

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row

    return g.db

@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()


@app.route("/" , methods=["GET", "POST"])
def index():
    db = get_db()
    errors= db.execute("SELECT * FROM errors WHERE deleted =0").fetchall()

    return render_template("main.html", errors=errors)

@app.route("/form", methods=["GET","POST"])
def form():
    if request.method =="POST":
        date = request.form["date"]
        category = request.form["category"]
        content = request.form["content"]
        fix = request.form["fix"]

        db = get_db()
        db.execute("INSERT INTO errors (date, category, content, fix)VALUES (?,?,?,?)",(date, category, content, fix))
        db.commit()

        return redirect(url_for('index'))
    
    return render_template("form.html")

@app.route("/edit/<int:id>", methods=["GET","POST"])
def edit(id):
    if request.method =="POST":
        date = request.form["date"]
        category = request.form["category"]
        content = request.form["content"]
        fix = request.form["fix"]

        db = get_db()
        db.execute("UPDATE errors SET \
                   date=?,\
                    category=?,\
                   content=?, \
                   fix=? \
                   WHERE id=?",(date,category,content,fix,id))
        db.commit()

        return redirect(url_for('index'))
    
    db = get_db()
    error= db.execute("SELECT * FROM errors WHERE id=?",(id,)).fetchone()

    return render_template("edit.jinja2",error=error)


@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    
    db = get_db()
    db.execute("UPDATE errors SET deleted=? WHERE id=?",(1,id))
    db.commit()


    return redirect(url_for('index'))


@app.route("/deleted_log")
def deleted_log():

    db = get_db()
    d_log = db.execute("SELECT * FROM errors WHERE deleted =1").fetchall()

    return render_template("deleted.html",d_log=d_log)

@app.route("/restore/<int:id>",methods=["POST"] )
def restore(id):

    db = get_db()
    db.execute("UPDATE errors SET deleted = ? WHERE id=?",(0,id))
    db.commit()

    return redirect(url_for('index'))




if __name__ ==  "__main__":
    app.run(debug=True)