import os
from flask import Flask
import uuid    #Universally Unique Identifier.
from datetime import timedelta
from flask import render_template, redirect, url_for, session, flash, request
from flask_wtf.csrf import CSRFProtect
from dotenv import load_dotenv

from models import db, Task
from form import TaskForm
load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasks.db"
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
# Enable only once the app is served over HTTPS:
# app.config["SESSION_COOKIE_SECURE"] = True
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days=365)

db.init_app(app)
csrf = CSRFProtect(app)


with app.app_context():
    db.create_all()

#Helper_Function
def get_owner_id():
    #Give each browser a random ID, stored in the signed session cookie
    if "owner_id" not in session:
        session["owner_id"]=uuid.uuid4().hex
    session.permanent = True
    return session["owner_id"]


# ---- routes go here ----
@app.route("/", methods=["GET", "POST"])
def home():
    owner = get_owner_id()
    form = TaskForm()
    if form.validate_on_submit():
        if Task.query.filter_by(owner_id=owner).count() < 200:
            db.session.add(Task(name=form.name.data.strip(), owner_id=owner))
            db.session.commit()
            flash("Task added successfully!", "success")
        else:
            flash("You've reached the 200-task limit.", "error")
        return redirect(url_for("home"))

    current_filter = request.args.get("filter", "all")
    q = request.args.get("q", "").strip()

    mine = Task.query.filter_by(owner_id=owner) #gets individual owner tasks
    total = mine.count()
    completed = mine.filter_by(done=True).count()
    pending = total - completed

    #filtering and searching
    query = mine
    if current_filter == "pending":
        query = query.filter_by(done=False)
    elif current_filter == "completed":
        query = query.filter_by(done=True)
    if q:
        query = query.filter(Task.name.icontains(q, autoescape=True))

    tasks = query.order_by(Task.id.desc()).all()
    return render_template(
        "index.html", form=form, tasks=tasks,
        total=total, completed=completed, pending=pending,
        current_filter=current_filter, q=q,
    )


@app.route("/tasks/<int:task_id>/edit", methods=["GET", "POST"])
def edit_task(task_id):
    task = Task.query.filter_by(id=task_id, owner_id=get_owner_id()).first_or_404()
    form = TaskForm(obj=task)  # pre-fills the input with the current name
    if form.validate_on_submit():
        task.name = form.name.data.strip()
        db.session.commit()
        flash("Task updated.", "success")
        return redirect(url_for("home"))
    return render_template("edit.html", form=form, task=task)


@app.route("/tasks/<int:task_id>/toggle", methods=["POST"])
def toggle_task(task_id):
    task = Task.query.filter_by(id=task_id, owner_id=get_owner_id()).first_or_404()
    task.done = not task.done
    db.session.commit()

    return redirect(url_for("home",
                            filter=request.form.get("filter", "all"),
                            q=request.form.get("q", "")))


@app.route("/tasks/<int:task_id>/delete", methods=["POST"])
def delete_task(task_id):
    task = Task.query.filter_by(id=task_id, owner_id=get_owner_id()).first_or_404()
    name = task.name  # save the name before deleting
    db.session.delete(task)
    db.session.commit()
    flash(f'"{name}" was deleted.', "success")
    return redirect(url_for("home"))








if __name__ == "__main__":
    app.run(debug=False)  # set to False in production
















