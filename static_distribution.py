import time

# Simulasi task (lama proses beda)
tasks = [5, 2, 3, 7]  # tidak merata

def worker(name, workload):
    print(f"{name} mulai dengan {workload} task")
    time.sleep(workload)
    print(f"{name} selesai")

start = time.time()

# Static uneven distribution
worker("Processor 1", tasks[0])  # paling berat
worker("Processor 2", tasks[1])
worker("Processor 3", tasks[2])
worker("Processor 4", tasks[3])

end = time.time()

print("Total waktu:", end - start)