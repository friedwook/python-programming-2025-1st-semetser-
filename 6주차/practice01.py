#slide 23
#이 프로그램은 9번 라인부터 시작

order_detail = []

def make_order(name, qty):
    order_detail.append({'이름':name, '수량':qty})

print(order_detail) #function call
make_order('아메리카노', 2) #function call
make_order('플랫화이트', 1) #function call
print(order_detail)