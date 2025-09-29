from tkinter import *
window = Tk()
path1 = "G:\\내 드라이브\\2025\\파이썬 프로그래밍\\실습 파일\\9주차\\WindowProgramming\\img.gif"
photo1 = PhotoImage(file=path1) #gif 만 가능
label1 = Label(window, image=photo1)
photo2 = PhotoImage(file=path1) #gif 만 가능
label2 = Label(window, image=photo2)

label1.pack(side=RIGHT)
label2.pack(side=LEFT)

window.mainloop()