import threading as t 
def task(name):
    print(f"{name} is starting")
t1 = t.Thread(target=task, args=("Thread-1",))
t2 = t.Thread(target=task, args=("Thread-2",))
t1.start()
t2.start()
t1.join()
t2.join()
print("All tasks completed.")