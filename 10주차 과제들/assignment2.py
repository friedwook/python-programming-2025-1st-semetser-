import path
inFp = None
inList, inStr = [], ""
count = 0

inFp = open(path.path_of_data1,'r',encoding='UTF-8')

inList = inFp.readlines()

for i in inList : 
    count = count +1
    print( count ,' : '+ i,  end = "")

inFp.close()