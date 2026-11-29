import threading 
import time

count=0
def increment():
    global count
    for _ in range(1000):
        current = count;
        time.sleep(0.008)
        count = current +1
        
threads =[
    threading.Thread(target=increment),
    threading.Thread(target=increment)
]

start = time.perf_counter()
for th in threads:
    th.start()
    #th.join()

for th in threads:
    th.join()

print(f"Time to complete = {time.perf_counter() - start:.5f} s. Value of count = {count}")
