from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["etl_project"]
destination_collection = db["destination_collection"]

# Remove duplicate documents based on `_id`
print("\n" + "-" * 50)
print("Cleaning Data: Removing Duplicates")
print("-" * 50 + "\n")

unique_ids = set()
cleaned_count = 0

documents = destination_collection.find()
for document in documents:
    if document["_id"] in unique_ids:
        destination_collection.delete_one({"_id": document["_id"]})
        cleaned_count += 1
    else:
        unique_ids.add(document["_id"])

print(f"Total Duplicates Removed: {cleaned_count}")

print("\n" + "-" * 50)
print("Data Cleaning Completed")
print("-" * 50 + "\n")
