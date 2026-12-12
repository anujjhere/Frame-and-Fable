# Frame&Fable

Search movies by mood ("dark crime thriller") and browse the top-rated matches in a circle carousel
you can search by any mood you are experiencing 

- It has very clean and user interaction friendly UI design
- Feel good theme

<img width="1298" height="696" alt="Screenshot From 2026-12-12 10-40-15" src="https://github.com/user-attachments/assets/e977a825-6c8f-4c18-8968-ddb162908d14" />

After searching thriller it gives you this type of choices:

<img width="1298" height="696" alt="Screenshot From 2026-12-12 10-40-46" src="https://github.com/user-attachments/assets/2de263e6-b7cb-4527-a4ed-e62c78ece19d" />



## Run it
1. `pip install -r requirements.txt`
2. Download `title.basics.tsv.gz` and `title.ratings.tsv.gz` from https://datasets.imdbws.com/ into this folder
3. `python build_data.py`
4. Copy `.env.example` to `.env` and add a free OMDb key from https://www.omdbapi.com/apikey.aspx
5. `python app.py`, then open http://127.0.0.1:5000

Built with Flask, JavaScript and IMDb's non-commercial datasets.

