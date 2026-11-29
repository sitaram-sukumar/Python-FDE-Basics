import time as t;
import multiprocessing as mp;

def CheckPrime(num):
    if num<2 :
        return True;
    LastVal = int(num/2);
    for i in range(2, LastVal):
        if num%i == 0 :
            return False;
    return True;

def CountPrimes(start, end):
    count = 0;
    for i in range(start,end):
        if CheckPrime(i) == True:
            count +=1
            
    return count;

def worker(start, end, result_queue):
    result = CountPrimes(start, end);
    result_queue.put(result)

if __name__=="__main__":
    ranges = [(2,50000),(50001,100000),(100001,150000),(150001,200000)]
    result_queue = mp.Queue();
    process = []
        
    stTime = t.perf_counter();
    for start,end in ranges:
        proc = mp.Process(
            target=worker,
            args=(start, end, result_queue)
        )
        process.append(proc)
        proc.start()
        
    for proc in process:
        proc.join()
    
    total_count = sum(result_queue.get() for _ in process)
    
    print(f"Total = {total_count} .Time to complete {t.perf_counter()-stTime:.5f} sec")
    
    
