import pymongo
import threading
from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["etl_project"]
source_collection = db["source_collection"]
destination_collection = db["destination_collection"]

def transfer_data():
    documents = list(source_collection.find())
    try:
        destination_collection.insert_many(documents, ordered=False)  # Skips duplicates
    except pymongo.errors.BulkWriteError as e:
        print(f"Duplicate Key Error: {len(e.details['writeErrors'])} documents skipped.")
    
threads = []
for _ in range(4):  # Using 4 threads
    thread = threading.Thread(target=transfer_data)
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("Multithreading Data Transfer Completed")
