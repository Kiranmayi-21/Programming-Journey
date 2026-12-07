import tkinter as tk
def greet():
    output.config(text=f"Hello,{name_entry.get()}!")
root=tk.Tk()
root.title("Widgets Example")
root.geometry("300x200")
#Label
tk.Label(root,text="Enter your name:").pack()
#entry (text input)
name_entry = tk.Entry(root)
name_entry.pack()
#button
greet_button=tk.Button(root,text="Greet",command=greet)
greet_button.pack()
output =tk.Label(root,text="")
output.pack()
root.mainloop()