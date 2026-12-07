import tkinter as tk 
#create the main window
root= tk.Tk() 
root.title("My First GUI") #window title
root.geometry("300x200")  #size: width x height
# add  a label widget
label= tk.Label(root, text="Hello,Tkinter!",font=("Arial",20))
label.pack()
# run the application
root.mainloop()