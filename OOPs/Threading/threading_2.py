import time
import threading

def check_serv(serv_name):
    print(f"\nChecking for {serv_name}" )
    time.sleep(3)
    print(f"\n{serv_name} responding" )

threads[]

start = time.perf_counter()

thread = threading.Thread(
    target=check_serv,
    args=("Weather API",)
)

thread.start()
#thread.join()

elapsed = time.perf_counter() - start
print("\nmonitoring check completed" )
print(f"\n Time Takes: {elapsed:.2f} seconds" )