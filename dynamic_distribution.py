import time
import queue
import threading

tasks = queue.Queue()

# task tidak merata
for t in [5, 2, 3, 7]:
    tasks.put(t)

def worker(name):
    while not tasks.empty():
        task = tasks.get()
        print(f"{name} mengerjakan task {task}")
        time.sleep(task)
        print(f"{name} selesai task {task}")
        tasks.task_done()

start = time.time()

threads = []
for i in range(4):
    t = threading.Thread(target=worker, args=(f"Processor {i+1}",))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

end = time.time()

print("Total waktu:", end - start)