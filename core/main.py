from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__,
            template_folder="templates",
            static_folder="static")


tasks = [
    {"id": 1, "title": "Learn Flask basics", "done": False},
    {"id": 2, "title": "Write first Flask app", "done": False},
    {"id": 3, "title": "Understand Jinja templates", "done": False}
]

@app.route("/tasks")
def tasks_list():
    return render_template("/todo/tasks-list.html", tasks=tasks)


@app.route("/tasks/add", methods=["POST"])
def tasks_add():
    new_task = request.form.get("title")
    if new_task:        
        new_id = tasks[-1]["id"] + 1 if tasks else 1
        tasks.append({"id": new_id, "title": new_task, "done": False})
    return redirect(url_for("tasks_list"))



@app.route("/tasks/edit/<int:task_id>", methods=["GET", "POST"])
def tasks_edit(task_id):
    task = next((item for item in tasks if item["id"] == task_id), None)

    if not task:
        return redirect(url_for("tasks_list"))

    if request.method == "POST":
        new_task = request.form.get("title")
        task["title"] = new_task
        return redirect(url_for("tasks_list"))
    
    return render_template("/todo/tasks-edit.html", task=task)


@app.route("/tasks/delete/<int:task_id>")
def tasks_delete(task_id):
    global tasks
    tasks = [task for task in tasks if task["id"] != task_id]
    return redirect(url_for("tasks_list"))