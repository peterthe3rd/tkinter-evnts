from tkinter import *
from tkinter import messagebox

window=Tk()
window.geometry("400x400")

def show_message():
    messagebox.showwarning("Warning there's a virus in your computer")

button=Button(window, text="scan for virus",command=show_message)
button.pack()

window.mainloop()