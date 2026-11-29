import time as t
from concurrent.futures import ThreadPoolExecutor as tpf

def check_service(service_Name):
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
    results = exec.map(check_service, servicesNew)
    
    for result in results:
        print(result)
    
print(f"Time to complete: {t.perf_counter()-stTime:.2f} sec")