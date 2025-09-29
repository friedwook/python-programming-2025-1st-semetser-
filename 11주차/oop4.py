class Car :
    name = ""
    speed = 0

    def __init__(self, name, speed):
        self.name = name
        self.speed = speed

    def getName(self):
        return self.name
    
    def getSpeed(self) :
        return self.speed

Car1, Car2 = None, None
myCar1 = Car("아우디", 0)
myCar2 = Car("벤츠", 0)

print("%s의 현재 속도는 %dkm 입니다."%(myCar1.name, myCar1.speed))
print("%s의" \
" 현재 속도는 %dkm 입니다."%(myCar2.name, myCar2.speed))