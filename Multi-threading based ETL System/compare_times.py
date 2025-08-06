import os
import time

scripts = [
    "data_transfer1.py",   # Case 1: One-by-One Transfer
    "data_transfer2.py",   # Case 2: Import-Export
    "multithreading.py"    # Case 3: Multithreading
]

execution_times = {}

for script in scripts:
    script_path = os.path.join(os.getcwd(), script)  # Get full file path
    if os.path.exists(script_path):
        print(f"\nRunning {script}...")
        start_time = time.time()
        os.system(f"python {script}")
        end_time = time.time()
        execution_times[script] = end_time - start_time
    else:
        print(f"❌ Error: {script} not found!")

print("\nExecution times:")
for script, exec_time in execution_times.items():
    print(f"{script}: {exec_time:.2f} seconds")
    
    
    
# Save execution times to a file
with open("execution_times.txt", "w") as f:
    for script, exec_time in execution_times.items():
        f.write(f"{script}: {exec_time:.2f} seconds\n")

# Print results
print("\nExecution times:")
for script, exec_time in execution_times.items():
    print(f"{script}: {exec_time:.2f} seconds")
