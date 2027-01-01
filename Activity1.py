from tkinter import *

root = Tk()
root.geometry("400x400")
root.title("Main")

def topwin():
    top = Toplevel()
    top.geometry("200x200")
    top.title("Top Window")

    label = Label(top, text="This is a top window")
    label.pack()

    top.mainloop()

main_label = Label(root, text="This is the main window")
btn = Button(root, text="Open Top Window", command=topwin)
main_label.pack()
btn.pack()

root.mainloop()
