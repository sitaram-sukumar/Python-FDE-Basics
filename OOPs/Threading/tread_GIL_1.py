import time as t
import threading as th
def cal():
    print("Inside cal()")
    total = 0
    for i in range(20_000_000):
        total += i
    return total

start = t.perf_counter()
t1 = th.Thread(target= cal)
t2 = th.Thread(target=cal)
t1.start()
t.sleep(2)
t2.start()

t1.join()
t2.join()

print("Time for computation: ", t.perf_counter()-start)