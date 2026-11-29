import time

def IsPrime(num):
    if num<2:
        return False;
    
    for divisor in range( 2,int(num/2) ):
        if num%divisor==0:
            return False
        
    return True;
    
def countPrimes(start, end):
    count = 0;
    for num in range(start, end):
        if IsPrime(num)== True:
            count+=1;
            
    return count;

if __name__ == "__main__":
    start = 1
    end = 200000
    stTime = time.perf_counter();
    counter = countPrimes(start, end);
    print(f"primes between {start} and {end} = {counter}. Cal Time = {time.perf_counter()-stTime:.5f} sec")
    