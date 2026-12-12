import json
import re
from html import escape
from urllib.parse import quote

from flask import Flask, Response, jsonify, request, send_from_directory

app = Flask(__name__, static_folder="static", static_url_path="")

# load the movie list once, when the server starts
with open("movies.json", encoding="utf-8") as f:
    MOVIES = json.load(f)

# word the user may type -> IMDb genre
MOODS = {
    "crime": "crime", "thriller": "thriller", "mystery": "mystery",
    "horror": "horror", "scary": "horror",
    "happy": "comedy", "funny": "comedy", "comedy": "comedy",
    "romantic": "romance", "romance": "romance",
    "action": "action", "drama": "drama", "sci-fi": "sci-fi",
    "fantasy": "fantasy", "animation": "animation", "adventure": "adventure",
    "family": "family", "war": "war", "music": "music",
}


def wrap(title, width=12):
    """Split a title into short lines, e.g. 'Zindagi Na / Milegi / Dobara'."""
    lines, line = [], ""
    for word in title.split():
        candidate = f"{line} {word}".strip()
        if len(candidate) > width and line:
            lines.append(line)
            line = word
        else:
            line = candidate
    lines.append(line)
    return lines[:4]


@app.route("/")
def home():
    return send_from_directory("static", "index.html")


@app.route("/poster")
def poster():
    """Draw a poster picture (SVG): coloured gradient + the movie title."""
    title = request.args.get("title", "Movie")[:60]
    hue = 0
    for ch in title:
        hue = (hue * 31 + ord(ch)) % 360

    text = "".join(
        f'<text x="120" y="{150 + i * 30}" text-anchor="middle" font-size="24" '
        f'font-family="sans-serif" font-weight="bold" fill="white">{escape(line)}</text>'
        for i, line in enumerate(wrap(title))
    )
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="240" height="340">'
        '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="hsl({hue},60%,35%)"/>'
        f'<stop offset="1" stop-color="hsl({(hue + 60) % 360},60%,15%)"/>'
        '</linearGradient></defs>'
        f'<rect width="240" height="340" fill="url(#g)"/>{text}</svg>'
    )
    return Response(svg, mimetype="image/svg+xml")


@app.route("/api/search")
def search():
    query = request.args.get("q", "").strip().lower()
    if not query:
        return jsonify(error="Type something first."), 400

    # which mood words did the user type?
    words = re.findall(r"[a-z-]+", query)
    wanted = {MOODS[w] for w in words if w in MOODS}

    if wanted:
        def score(movie):                      # how many wanted genres it has
            return len(wanted & set(movie["genres"]))

        matches = [m for m in MOVIES if score(m) > 0]
        # most matching genres first, then highest rating
        matches.sort(key=lambda m: (score(m), m["rating"]), reverse=True)
    else:
        # no mood words: treat it as part of a title
        matches = [m for m in MOVIES if query in m["title"].lower()]
        matches.sort(key=lambda m: m["rating"], reverse=True)

    results = [
        {
            "title": m["title"],
            "rating": m["rating"],
            "about": f'{m["year"]} · {", ".join(m["genres"])}',
            "poster": "/poster?title=" + quote(m["title"]),
        }
        for m in matches[:20]                  # top 20 only
    ]
    return jsonify(movies=results)


if __name__ == "__main__":
    app.run(debug=True)