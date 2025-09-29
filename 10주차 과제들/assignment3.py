import path

outFp = None
outStr = ''

fileName = input('파일 이름을 입력해주세요')
outFp = open(path.path_of_fileTest + fileName + '.txt','w')
while True :
    outStr = input('내용 입력')
    if outStr != '' :
        outFp.writelines(outStr+'\n')
    else :
        break

outFp.close()
print('--정상적으로 파일에 씀--')