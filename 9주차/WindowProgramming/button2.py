from tkinter import *
from tkinter import messagebox

## 함수 선언 부분 ##
def myFunc():
    messagebox.showinfo("강아지 버튼", "난 너만의 공.아.지.")

## 메인 코드 부분 ##
window = Tk()

photo = PhotoImage(file="G:\\내 드라이브\\2025\\파이썬 프로그래밍\\실습 파일\\9주차\\WindowProgramming\\img.gif")
button1 = Button(window, image=photo, command=myFunc)

button1.pack()

window.mainloop()