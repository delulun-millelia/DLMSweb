from flask import Flask, render_template, request, redirect, url_for, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "posts.json")


def load_posts():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_posts(posts):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(posts, f, ensure_ascii=False, indent=2)


@app.route("/")
def index():
    posts = load_posts()
    posts_sorted = sorted(posts, key=lambda p: p["created_at"], reverse=True)
    return render_template("index.html", posts=posts_sorted)


@app.route("/post", methods=["POST"])
def create_post():
    name = request.form.get("name", "").strip()
    content = request.form.get("content", "").strip()

    if not name or not content:
        return redirect(url_for("index"))

    posts = load_posts()
    new_post = {
        "id": int(datetime.now().timestamp() * 1000),
        "name": name,
        "content": content,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    posts.append(new_post)
    save_posts(posts)

    return redirect(url_for("index"))


@app.route("/delete/<int:post_id>", methods=["POST"])
def delete_post(post_id):
    posts = load_posts()
    posts = [p for p in posts if p["id"] != post_id]
    save_posts(posts)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
