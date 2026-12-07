import threading 
import time
def download_file(file_name,delay):
    print(f"Starting download: {file_name}")
    time.sleep(delay)     #Simulate time taken to download
    print(f"Completed download: {file_name}")
# create threads for multiple downloads 
t1=threading.Thread(target=download_file,args=("file1.txt", 3))
t2=threading.Thread(target=download_file,args=("file2.txt", 2))
t3=threading.Thread(target=download_file,args=("file3.txt", 1))
t1.start()
t2.start()
t3.start()
# the main thread can do other work while downloads happen
print("Main program is doing other work...")
t1.join()
t2.join()
t3.join()
print("All downloads complted!")
print("Main program is exiting.")