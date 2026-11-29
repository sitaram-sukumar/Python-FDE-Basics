import threading 
import time 

def deployService(servName, timeToDeploy): 
    print(f"Deploying {servName} service") 
    time.sleep(timeToDeploy) 
    print(f"{servName} service complete")
    
start = time.perf_counter()

lstThreads: list[threading.Thread] = []
services = [("Weather API", 3), 
            ("Payment API", 5), 
            ("User API", 4)]


for serv in services:
    th = threading.Thread(target=deployService, 
                         args=(serv[0], serv[1]))
    lstThreads.append(th)
    th.start()
    # th.join()   #<-- takes 12 s to complete
    
for th in lstThreads:
    th.join()   # <--  takes 5 s to complete
    
print(f"All checks completed in {time.perf_counter()-start:.5f} s")