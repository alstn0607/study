# 과제1 - 구구단을 세로로 출력하세요

for i in range(1, 10) :
    for dan in range(2, 10) :
        print("%d * %d = %d\t" % (dan, i, dan*i), end="")
    print()


# 과제 2

for row in range(1,6):
    for i in range(1,6):
        if row == 3 and i == 3 :
            print("너\t", end = " ")
        else:
            print(("2\t"),end=" ")
    print()