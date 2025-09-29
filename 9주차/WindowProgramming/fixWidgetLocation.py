from tkinter import *

## 전역 변수 선언 부분 ##
btnlist = [None]*9
frameList = ["1.gif","2.gif","3.gif","4.gif","5.gif","6.gif","7.gif","8.gif","9.gif"]
PhotoList = [None] * 9
i,k = 0,0
xPos, yPos = 0, 0
num = 0

## 메인 코드 부분 ##
window = Tk()
window.geometry("210x210")

for i in range(0, 9):
    PhotoList[i]=PhotoImage(file="G:\\내 드라이브\\2025\\파이썬 프로그래밍\\실습 파일\\9주차\\WindowProgramming\\"+frameList[i])
    btnlist[i] = Button(window, image=PhotoList[i])

for i in range(0, 3):
    for k in range(0, 3):
        btnlist[num].place(x=xPos, y=yPos)
        num += 1
        xPos += 70
    xPos = 0
    yPos += 70

window.mainloop()