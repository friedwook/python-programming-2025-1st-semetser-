#fileTest2 의 변형

inFp = None
inStr = ""
numCount = 0

inFp = open("C:\\Users\\jj\\Desktop\\새 폴더\\FileTest\\data1.txt",'r',encoding='UTF-8')

while True:
    inStr = inFp.readline()
    numCount = numCount + 1
    if inStr == "" : 
        break
    print("%d : %s"%(numCount,inStr),end="")

inFp.close()