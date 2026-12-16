from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.config["SECRET_KEY"] = "beginner-friendly-secret-key"

chores = [
    {"title": "Wash the dishes", "done": True},
    {"title": "Take out the trash", "done": False},
]


@app.route("/")
def index():
    return render_template("index.html", chores=chores)


@app.route("/add", methods=["GET", "POST"])
def add_chore():
    if request.method == "POST":
        title = request.form.get("title", "").strip()

        if title:
            chores.append({"title": title, "done": False})
            flash("Chore added successfully!", "success")
            return redirect(url_for("index"))

        flash("Please enter a chore before submitting.", "warning")

    return render_template("add.html")


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
