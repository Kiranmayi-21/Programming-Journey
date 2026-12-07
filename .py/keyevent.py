import tkinter as tk
def on_key(event):
    print(f"Key pressed:{event.char}")
root=tk.Tk()
root.bind("<Key>",on_key)   #any key register press triggers on_key()
root.mainloop()

 