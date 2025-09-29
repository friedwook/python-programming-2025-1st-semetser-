from tkinter import *
from time import *

## 전역 변수 선언 부분 ##
frameList = ["1.gif","2.gif","3.gif","4.gif","5.gif","6.gif","7.gif","8.gif","9.gif"]
photoList = [None] * 9
num = 0

## 함수 선언 부분 ##
def clickNext() :
    global num
    num += 1
    if num > 8:
        num = 0
    photo = PhotoImage(file="G:\\내 드라이브\\2025\\파이썬 프로그래밍\\실습 파일\\9주차\\WindowProgramming\\"+frameList[num])
    pLabel.configure(image=photo)
    pLabel.image = photo

def clickPrev() :
    global num
    num -= 1
    if num < 0 :
        num = 8
    photo = PhotoImage(file="G:\\내 드라이브\\2025\\파이썬 프로그래밍\\실습 파일\\9주차\\WindowProgramming\\"+frameList[num])
    pLabel.configure(image=photo)
    pLabel.image = photo

## 메인 코드 부분 ##
window = Tk()
window.geometry("700x500")
window.title("사진 앨범 보기")

btnPrev = Button(window, text="<< 이전", command=clickPrev)
btnNext = Button(window, text="다음 >>", command=clickNext)

photo = PhotoImage(file="G:\\내 드라이브\\2025\\파이썬 프로그래밍\\실습 파일\\9주차\\WindowProgramming\\"+frameList[0])
pLabel = Label(window, image = photo)

btnPrev.place(x=250, y = 10)
btnNext.place(x=400, y = 10)
pLabel.place(x=15, y=50)

window.resizable(width=False, height=False)
window.mainloop()