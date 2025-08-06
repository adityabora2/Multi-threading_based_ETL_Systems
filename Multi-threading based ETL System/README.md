# 🚀 Multithreading ETL Project using MongoDB  

## 📌 Overview  
This project implements an **ETL (Extract, Transform, Load) process using multithreading** to compare different data transfer approaches in MongoDB. It aims to optimize data migration efficiency and measure execution times for different transfer methods.  

## 🎯 **Key Features**  
✅ **Single-threaded data transfer** (One-by-one insertion)  
✅ **Bulk import/export approach**  
✅ **Multithreaded data transfer for efficiency**  
✅ **Execution time comparison of different methods**  
✅ **Handles duplicate key errors and skips duplicates**  
✅ **Visual graph representation of performance differences**  

## 🏗 **Project Structure**  
```
Multithreading_ETL/
│-- data_transfer1.py   # Inserts data one by one
│-- data_transfer2.py   # Bulk insert/export data
│-- multithreading.py   # Multithreaded data transfer
│-- compare_times.py    # Compares execution times
│-- graph.py            # Plots graph for performance comparison
│-- README.md           # Project documentation
```

## 🛠 **Technologies Used**  
🔹 Python (3.x)  
🔹 MongoDB (via PyMongo & MongoDB Compass)  
🔹 Multithreading  
🔹 Matplotlib (for graph visualization)  

---

## 🔄 **Data Transfer Methods**  
### 📌 **1. data_transfer1.py (One-by-One Insertion)**
- Inserts records into MongoDB **one at a time**.
- Simple but **slow** due to multiple database writes.

### 📌 **2. data_transfer2.py (Bulk Import/Export)**
- Uses **bulk insertion** to speed up data transfer.
- **Faster than one-by-one insertion**, but still limited by I/O.

### 📌 **3. multithreading.py (Parallel Processing)**
- Uses **multithreading** to process data in parallel.
- Aims to **speed up insertion** by utilizing multiple CPU threads.

### 📌 **4. compare_times.py (Performance Measurement)**
- Executes all three methods.
- Logs and displays **execution times** for comparison.

### 📌 **5. graph.py (Graph Visualization)**
- Plots a **bar graph** comparing execution times of all three methods.
- Provides insights into **which method is the most efficient**.

---

## 🏗 **Setup & Installation**  

### 1️⃣ **Prerequisites**  
Ensure you have the following installed:  
✔ **Python 3.x**  
✔ **MongoDB (running locally or in the cloud)**  
✔ **MongoDB Compass** (optional, for GUI monitoring)  

 

### 3️⃣ **Install Dependencies**  
```sh
pip install pymongo matplotlib
```

### 4️⃣ **Run the ETL Process**  
To measure execution times:  
```sh
python compare_times.py
```
To visualize performance with a graph:  
```sh
python graph.py
```

---

## ⚡ **Handling Duplicate Entries**  
This project ensures duplicate records **do not cause failures** by skipping them:  
```python
try:
    collection.insert_many(documents, ordered=False)  # Skips duplicates
except pymongo.errors.BulkWriteError as e:
    print(f"Duplicate Key Error: {len(e.details['writeErrors'])} documents skipped.")
```

---

## 📊 **Performance Analysis**  
Each method's execution time is dynamically recorded and displayed.  

**Example Execution Times:**  
| Method                 | Execution Time (Seconds) |
|------------------------|------------------------|
| One-by-One Insertion   | 1.60 sec               |
| Bulk Import/Export     | 1.63 sec               |
| Multithreading        | 1.38 sec               |

> 📌 **Note:** Execution times may vary based on system performance and MongoDB workload.  


🔥 **Efficient data transfer with multithreading & MongoDB!** 🚀  
