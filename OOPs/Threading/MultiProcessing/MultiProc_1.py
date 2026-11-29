import multiprocessing as mp
import time as t

def proc_job():
    print("Child Process: job started")
    t.sleep(10)
    print("Child Process: job completed")
    
if __name__ =="__main__":
    proc = mp.Process(target = proc_job);
    
    proc.start();
    print("Main Process : This is running");
    proc.join();
    print("Main Process : Is Now Complete");
    