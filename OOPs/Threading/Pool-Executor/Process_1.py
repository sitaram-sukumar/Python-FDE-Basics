import time as T
from concurrent.futures import ProcessPoolExecutor as PPE

def isPrime(num):
    if num<2:
        return True;
    iEnd = int(num/2);
    for divisor in range(2,iEnd):
        if num%divisor ==0 :
            return False;
    return True;

def countPrimes(start, end):
    count =0;
    for number in range(start,end):
        if isPrime(number):
            count+=1;
    return count

if __name__ == "__main__":
    ranges=[(2,50000),(50001,100000),(100001,150000),(150001,200000)]

    stTime = T.perf_counter();
    with PPE(max_workers=2) as executor:
        futures = [executor.submit(countPrimes, start,end)
                   for start, end in ranges ]
        results = [future.result() for future in futures]

    print("Counts: ", results)
    print("Total Primes", sum(results))        
    
    print(f"Total Time : {T.perf_counter()-stTime:.5f}")
    