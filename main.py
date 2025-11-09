# main.py
import pandas as pd
from mongo_connect import get_db_and_collection
import movie_operations as ops
from export_results import export_partial_data

def run_all(uri="mongodb://localhost:27017/"):
    client, db, coll = get_db_and_collection(uri)

    # 1. Import data from CSV (only if collection is empty)
    if coll.count_documents({}) == 0:
        df = pd.read_csv("movies.csv")
        # Try to convert numeric fields
        if "Votes" in df.columns:
            df["Votes"] = pd.to_numeric(df["Votes"], errors="coerce").fillna(0)
        if "year" in df.columns:
            df["year"] = pd.to_numeric(df["year"], errors="coerce").fillna(0).astype(int)

        data = df.to_dict(orient="records")
        coll.insert_many(data)
        print(f"Inserted {len(data)} records from CSV successfully!")

    # 2. Run CRUD operations
    sample = {
        "title": "New World",
        "year": 2022,
        "rating": "PG-13",
        "Director": "Ogbu Henry",
        "Votes": 5500
    }

    ops.add_movie(coll, sample)
    ops.get_movie_by_title(coll, "New World")
    ops.update_movie_rating(coll, "New World", "R")
    ops.get_movie_by_title(coll, "New World")
    ops.movies_after_1999(coll)
    ops.year_with_most_movies(coll)
    ops.average_votes_per_year(coll, 2007)
    ops.delete_movie(coll, "New World")

    # 3. Export result
    export_partial_data(coll)

if __name__ == "__main__":
    run_all()
