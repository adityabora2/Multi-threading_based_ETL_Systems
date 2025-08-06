import matplotlib.pyplot as plt
import os

# Dictionary to store execution times
execution_times = {}

# Run compare_times.py to get fresh execution times
print("\nRunning compare_times.py to fetch execution times...")
os.system("python compare_times.py")

# Read execution times from the output of compare_times.py
with open("execution_times.txt", "r") as f:
    for line in f:
        script, exec_time = line.strip().split(": ")
        execution_times[script] = float(exec_time.split()[0])  # Extract numerical value

# Plotting the execution times
plt.figure(figsize=(8, 5))
plt.bar(execution_times.keys(), execution_times.values(), color=["blue", "green", "red"])
plt.xlabel("Data Transfer Methods")
plt.ylabel("Execution Time (seconds)")
plt.title("Comparison of Data Transfer Methods in MongoDB")
plt.ylim(0, max(execution_times.values()) + 0.5)

# Display the graph
plt.show()
