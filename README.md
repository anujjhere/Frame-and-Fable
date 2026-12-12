# Frame&Fable

Search movies by mood ("dark crime thriller") and browse the top-rated matches in a circle carousel.

## Run it
1. `pip install -r requirements.txt`
2. Download `title.basics.tsv.gz` and `title.ratings.tsv.gz` from https://datasets.imdbws.com/ into this folder
3. `python build_data.py`
4. Copy `.env.example` to `.env` and add a free OMDb key from https://www.omdbapi.com/apikey.aspx
5. `python app.py`, then open http://127.0.0.1:5000

Built with Flask, JavaScript and IMDb's non-commercial datasets.

