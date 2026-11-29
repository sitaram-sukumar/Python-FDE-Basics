import time as t
from concurrent.futures import ThreadPoolExecutor as tpf

def check_service(service_Name):
    print(f"Checking service {service_Name}")
    t.sleep(2)
    return f"{service_Name}: healthy";

def check_service_New(service_Name):
    print(f"Checking service {service_Name[0]}")
    t.sleep(service_Name[1])
    return f"{service_Name[0]}: healthy";

services=[
    "CustomerAPI",
    "InventoryAPI",
    "Weather API",
    "Notification API",
    "VIN Details API",
    "Gold Prices API",
    "Stock API",
]

servicesNew=[
    ("CustomerAPI",2),
    ("InventoryAPI",3),
    ("Weather API",1),
    ("Notification API",4),
    ("VIN Details API",2),
    ("Gold Prices API",1.5),
    ("Stock API",3.5),
]

stTime = t.perf_counter();
with tpf(max_workers=3) as exec:
    print("Job is submitted")
    future = exec.submit(check_service, "Customer API")
    
    print("Service check complete?", future.done())
    result = future.result();
    print("Result: ", result);
    print("Service check complete?", future.done())
    
print(f"Time to complete: {t.perf_counter()-stTime:.2f} sec")