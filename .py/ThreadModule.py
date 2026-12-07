import  _thread
import time
def greet():
    for i in range(5):
        print("Hello from thread")
        time.sleep(1)
_thread.start_new_thread(greet,())
time.sleep(4)