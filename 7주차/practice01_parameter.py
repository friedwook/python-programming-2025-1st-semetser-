## 함수 선언 부분 ##
def para2_func(v1, v2) :
    result = 0
    result = v1 +v2
    return result

def para3_func(v1, v2, v3) :
    result= 0
    result = v1 + v2 + v3
    return result

## 전역 변수 선언 부분 ##
hap = 0

## 메인 코드 부분 ##
hap = para2_func(10, 20)
print("매개변수가 2개인 함수를 호출한 결과 ==> %d"%hap)
hap = para3_func(10, 20, 30)
print("매개변수가 3개인 함수를 호출한 결과 ==> %d"%hap)

#-----------------------------------#
## 함수 선언 부분 ##
def para_func(*para) : #*변수 형태로 매개변수로 설정하면 변수의 수와 관계없이 코딩 가능
    result = 0 #이부분이 필요하다?
    for num in para :
        result = result + num

    return result

## 전역 변수 선언 부분 ##
hap = 0

## 메인 코드 부분 ##
hap = para_func
hap = para_func(10, 20)
print("매개변수가 2개인 함수를 호출한 결과 ==> %d"%hap)
hap = para_func(10, 20, 30)
print("매개변수가 3개인 함수를 호출한 결과 ==> %d"%hap)

#-----------------------------------#
## 함수 선언 부분
def dic_func(**para) :  #**변수 형태로 매개변수로 설정하면 매개변수를 딕셔너리 자료형으로 사용 가능능
    for k in para.keys() :
        print('%s --> %d명입니다.'%(k, para[k]))
    print(para)

dic_func(트와이스 = 9, 소녀시대 = 7, 걸스데이 = 4, 블랙핑크 = 4)
