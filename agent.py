import csv
from supabase import create_client

def run():
    sources = supabase.table("sources").select("*").eq("status", "pending").execute()

    if not sources.data:
        print("No pending rows")
        return

    for source in sources.data:
        print("Processing:", source["url"])

        with open(source["url"], newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)

            count = 0

            for row in reader:
                supabase.table("extracted_data").insert({
                    "source_id": source["id"],
                    "title": row["title"],
                    "ungraded": row["ungraded"],
                    "psa9": row["psa9"],
                    "psa10": row["psa10"]
                }).execute()

                count += 1

        print("Rows inserted:", count)

        supabase.table("sources").update({
            "status": "done"
        }).eq("id", source["id"]).execute()

if __name__ == "__main__":
    run()
