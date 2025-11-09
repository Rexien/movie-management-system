# export_results.py
import csv

def export_partial_data(coll, out_file="partial_data.csv"):
    cursor = coll.find({}, {"_id": 1, "title": 1, "year": 1, "rating": 1, "Director": 1})
    with open(out_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["_id", "title", "year", "rating", "Director"])
        for doc in cursor:
            writer.writerow([str(doc.get("_id")), doc.get("title"), doc.get("year"), doc.get("rating"), doc.get("Director")])
    print(f"Exported selected fields to {out_file} successfully!")
    return out_file
