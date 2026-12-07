import tkinter as tk 
def say_hello():
    print("Button clicked!")
root=tk.Tk()
btn=tk.Button(root,text="Click Me",command=say_hello)
btn.pack()
root.mainloop()