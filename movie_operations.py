# movie_operations.py
def add_movie(coll, movie):
    res = coll.insert_one(movie)
    print("Movie added with ID:", res.inserted_id)
    return res.inserted_id

def get_movie_by_title(coll, title):
    doc = coll.find_one({"title": title})
    if doc:
        print("Found Movie:", doc)
    else:
        print("Movie not found:", title)
    return doc

def update_movie_rating(coll, title, new_rating):
    res = coll.update_one({"title": title}, {"$set": {"rating": new_rating}})
    if res.matched_count:
        print(f"Updated '{title}' rating to {new_rating}.")
    else:
        print("No movie found to update:", title)
    return res.modified_count

def delete_movie(coll, title):
    res = coll.delete_one({"title": title})
    if res.deleted_count:
        print(f"Deleted movie '{title}'.")
    else:
        print("No movie found to delete:", title)
    return res.deleted_count

def year_with_most_movies(coll):
    pipeline = [
        {"$group": {"_id": "$year", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 1}
    ]
    result = list(coll.aggregate(pipeline))
    print("Year with Most Movies:", result)
    return result

def average_votes_per_year(coll, year):
    pipeline = [
        {"$match": {"year": year}},
        {"$group": {"_id": "$year", "avg_votes": {"$avg": "$Votes"}}}
    ]
    result = list(coll.aggregate(pipeline))
    print(f"Average Votes in {year}:", result)
    return result

def movies_after_1999(coll):
    count = coll.count_documents({"year": {"$gt": 1999}})
    print("Movies released after 1999:", count)
    return count
