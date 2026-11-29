import time as t
import multiprocessing as mp

def analyseImage(imgName, resultQueue):
    print(f"Analysing Image: {imgName}");
    #simulated detection result
    peopleDetected =4;
    t.sleep(2)
    resultQueue.put({
        "ImgName": imgName,
        "NumPeopleDetect": peopleDetected
    })

if __name__ == "__main__":
    results = mp.Queue()
    proc = mp.Process(target= analyseImage, args=("image1.jpg", results))
    print(f"Main Prog Starts")
    proc.start()
    proc.join()
    
    imgVal = results.get();
    print(f"Results = {imgVal}")
    print(f"Main Prog Ends")
    
    