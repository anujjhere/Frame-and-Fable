import csv
import gzip
import json

MIN_VOTES = 20000          # ignore movies that few people rated

# 1. ratings: keep only well-voted movies  (dictionary: id -> (rating, votes))
ratings = {}
with gzip.open("title.ratings.tsv.gz", "rt", encoding="utf-8") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        votes = int(row["numVotes"])
        if votes >= MIN_VOTES:
            ratings[row["tconst"]] = (float(row["averageRating"]), votes)

# 2. basics: join with ratings, keep only real movies
movies = []
with gzip.open("title.basics.tsv.gz", "rt", encoding="utf-8") as f:
    for row in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
        if row["titleType"] != "movie" or row["isAdult"] == "1":
            continue
        if row["tconst"] not in ratings:
            continue
        rating, votes = ratings[row["tconst"]]
        genres = [] if row["genres"] == "\\N" else row["genres"].lower().split(",")
        movies.append({
            "id": row["tconst"],
            "title": row["primaryTitle"],
            "year": row["startYear"],
            "genres": genres,
            "rating": rating,
            "votes": votes,
        })

# 3. highest rating first, then save
movies.sort(key=lambda m: m["rating"], reverse=True)
with open("movies.json", "w", encoding="utf-8") as f:
    json.dump(movies, f)

print("Saved", len(movies), "movies")