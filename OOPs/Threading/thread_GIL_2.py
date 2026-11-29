import time as t
import threading as th
def download(name):
    print(f"Starting Download via {name}")
    t.sleep(3)
    print(f"Completed Download via {name}")

start = t.perf_counter()
t1 = th.Thread(target= download, args=("JB007",))
t2 = th.Thread(target=download, args=("HPotter",))
t1.start()
t1.join()

t2.start()
t2.join()

print("Time for computation: ", t.perf_counter()-start)