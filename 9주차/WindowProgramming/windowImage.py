from tkinter import *
window = Tk()

photo = PhotoImage(file="파일경로") #gif 만 가능
label1 = Label(window, image=photo)

label1.pack()

window.mainloop()