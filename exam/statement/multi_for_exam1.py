# multi_for_exam1.py
# 구구단 출력하기
# [출력형태]
# 2 * 1 = 2     2 * 2 = 4 ......... 2 * 9 = 18
#   ......
# 9 * 1 = 9 .......... 9 * 9 = 81

# num1 = ""

# for code in range(2,10):
#     num1 = code
#     print()
    
#     for i in range(1,10):
#         num2 = num1 * i
#         print(f"{num1} * {i} = {num2}", end=", ")


# 산씨 코드
# for dan in range(2, 10):
#     print(f"[{dan}단]")
#     for num in range(1, 10):
#         print(f"{dan} x {num} = {dan * num:2}", end="   ")
#     print()

for dan in range(2,10) :
    for i in range(1, 10) :
        print("%d * %d = %d\t" % (dan, i, dan*i), end="")
    print()