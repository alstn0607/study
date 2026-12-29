# 두 사람이 주사위를 던져 더 큰 수가 나오면 이기도록 작업
#  A가 이기거나 B가 이기거나 비기는 결과가 출력될 수 있도록 작업하기
 
#  [출력형식]
#  A의 주사위:____
#  B의 주사위:____

#  A가 이겼습니다.(B가 이겼습니다. or 둘이 동일합니다.)

import random
num1 = random.randrange(1, 7)
num2 = random.randrange(1, 7)
print(f"A의 주사위 : {num1} \nB의 주사위 : {num2}")

if num1 > num2 :
    print("A가 이겼습니다.")
elif num1 < num2 :
    print("B가 이겼습니다.")
else :
    print("둘이 동일합니다.")