class Car :
    color = ""
    speed = 0

    def upSpeed(self, value) :
        if self.speed > 150 or value > 150:
            self.speed = 150
        else :
            self.speed += value
    
    def downSpeed(self, value) :
        self.speed -= value

    def printMessage() :
        print("시험 출력 입니다.")

car = Car()
car.upSpeed(200)
print(car.speed)