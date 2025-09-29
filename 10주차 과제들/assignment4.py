inFp, outFp = None, None

inFilePath = input('복사해갈 파일 경로을 입력해 주세요 :')
outFilePath = input('내용을 받을 파일의 경로를 입력해 주세요 :')

inFp = open(inFilePath,'r',encoding='UTF-8')
outFp = open(outFilePath, 'w',encoding='UTF-8')

inList = inFp.readlines()
for inStr in inList :
    outFp.writelines(inStr)

inFp.close()
outFp.close()

print('---파일이 정상적으로 복사되었음---')