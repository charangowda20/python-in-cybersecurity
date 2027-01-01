import os
import time
print("My python process is running")
print("Process ID: ",os.getpid())
print("parent process id:",os.getppid)
time.sleep(60)
print("Proces Completed")