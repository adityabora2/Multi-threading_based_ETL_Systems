import pymongo
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["etl_project"]
source_collection = db["source_collection"]
destination_collection = db["destination_collection"]

# Fetch documents from source
documents = list(source_collection.find())

try:
    destination_collection.insert_many(documents, ordered=False)  # Skips duplicates
except pymongo.errors.BulkWriteError as e:
    print(f"Duplicate Key Error: {len(e.details['writeErrors'])} documents skipped.")

print("Data Transfer Completed")
