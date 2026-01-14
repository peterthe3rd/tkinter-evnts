from tkinter import *

window = Tk()
window.geometry("400x400")
window.title("Event Handler ")

def handle_keypress(event):
    print(event.char)

def handle_click(event):
    print("the mouse has been clicked")
window.bind("<Key>", handle_keypress)


button=Button(window, text="Click Me")
button.pack()
button.bind("<Button-1>", handle_click)

window.mainloop()
