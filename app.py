# app.py

import os
from model import Base, engine, Task

from dotenv import load_dotenv
from sqlalchemy.orm import sessionmaker
from flask import Flask, render_template, request, redirect, url_for, abort, flash


load_dotenv()
app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(engine)


@app.route("/")
def index():
    with SessionLocal() as db:
        tasks = db.query(Task).all()
        return render_template("index.html", tasks=tasks)

@app.route("/tasks/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        title = request.form["title"].strip()
        description = request.form.get("description", "").strip() or None
        if not title:
            flash("O título da tarefa é obrigatório.", "error")
            return render_template("create.html"), 400
        with SessionLocal() as db:
            task = Task(title=title, description=description)
            db.add(task)
            db.commit()
            flash("Tarefa criada com sucesso!", "success")
        return redirect(url_for("index"))
    return render_template("create.html")

@app.route("/tasks/<int:task_id>", methods=["GET"])
def detail(task_id):
    with SessionLocal() as db:
        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            return render_template("index.html"), 404
        return render_template("detail.html", task=task)

@app.route("/tasks/<int:task_id>/edit", methods=["GET", "POST"])
def edit(task_id):
    with SessionLocal() as db:
        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            flash("Tarefa não encontrada.", "error")
            return render_template("index.html"), 404
        if request.method == "POST":
            done = False
            title = request.form["title"]
            description = request.form["description"]
            done = True if request.form.get("is_completed") == "on" else False

            task.title = title
            task.description = description or None
            task.is_completed = done

            db.add(task)
            db.commit()
            db.refresh(task)
            flash("Tarefa atualizada com sucesso!", "success")
            return redirect(url_for("detail", task_id=task.id))
        return render_template("edit.html", task=task)

@app.route("/tasks/<int:task_id>/delete", methods=["POST"])
def delete(task_id):
    with SessionLocal() as db:
        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            flash("Tarefa não encontrada.", "error")
            return render_template("index.html"), 404
        db.delete(task)
        db.commit()
        flash("Tarefa excluída com sucesso!", "success")
        return redirect(url_for("index"))

@app.route("/tasks/<int:task_id>/complete", methods=["POST"])
def complete(task_id):
    with SessionLocal() as db:
        task = db.query(Task).filter(Task.id == task_id).first()
        if not task:
            flash("Tarefa não encontrada.", "error")
            return render_template("index.html"), 404
        task.is_completed = True
        db.commit()
        flash("Tarefa marcada como concluída!", "success")
        return redirect(url_for("detail", task_id=task_id))


if __name__ == "__main__":
    app.run(debug=True)
