from tkinter import *
window = Tk()

btnList = [None]*3

for i in range(0,3) :
    btnList[i] = Button(window, text="버튼" + str(i + 1))

for btn in btnList :
    btn.pack(side = TOP, fil=X) # 오른쪽부터 차례대로 정렬, pad 는 여백을 의미, ipad는 안쪽 여백

window.mainloop()