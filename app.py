from flask import Flask, render_template, request, redirect, url_for, abort

app = Flask(__name__)

movies = [
    {"id": 1, "title": "The Shawshank Redemption", "director": "Frank Darabont",       "year": "1994", "genre": "Drama"},
    {"id": 2, "title": "The Godfather",           "director": "Francis Ford Coppola", "year": "1972", "genre": "Crime"},
    {"id": 3, "title": "Inception",               "director": "Christopher Nolan",    "year": "2010", "genre": "Sci-Fi"},
]
next_id = 4


def find_movie(movie_id):
    return next((m for m in movies if m["id"] == movie_id), None)


@app.route("/")
def index():
    q = request.args.get("q", "").strip()
    query = q.lower()
    filtered = [m for m in movies if query in m["title"].lower()] if query else movies
    return render_template("index.html", movies=filtered, q=q)


@app.route("/movies/<int:movie_id>")
def show(movie_id):
    movie = find_movie(movie_id)
    if not movie:
        abort(404)
    return render_template("show.html", movie=movie)


@app.route("/movies/new")
def new():
    return render_template("new.html")


@app.route("/movies", methods=["POST"])
def create():
    global next_id

    title = request.form.get("title", "").strip()
    if not title:
        return render_template(
            "new.html", error="Title is required", form=request.form
        ), 400

    movie = {
        "id": next_id,
        "title": title,
        "director": request.form.get("director", "").strip(),
        "year": request.form.get("year", "").strip(),
        "genre": request.form.get("genre", "").strip(),
    }
    movies.append(movie)
    next_id += 1
    return redirect(url_for("index"))


@app.route("/movies/<int:movie_id>/edit")
def edit(movie_id):
    movie = find_movie(movie_id)
    if not movie:
        abort(404)
    return render_template("edit.html", movie=movie)


@app.route("/movies/<int:movie_id>", methods=["POST"])
def update(movie_id):
    movie = find_movie(movie_id)
    if not movie:
        abort(404)

    title = request.form.get("title", "").strip()
    if not title:
        return render_template(
            "edit.html", movie=movie, error="Title is required"
        ), 400

    movie["title"] = title
    movie["director"] = request.form.get("director", "").strip()
    movie["year"] = request.form.get("year", "").strip()
    movie["genre"] = request.form.get("genre", "").strip()
    return redirect(url_for("show", movie_id=movie_id))


@app.route("/movies/<int:movie_id>/delete", methods=["POST"])
def delete(movie_id):
    movie = find_movie(movie_id)
    if not movie:
        abort(404)
    movies.remove(movie)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)