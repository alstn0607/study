# for_exam1.py
# 구구단을 입력 받아서 입력 받은 단을 출력
# [출력형식]
# 단: 9
# 9 * 1 = 9
# 9 * 2 = 18
# ....
# 9 * 9 = 81

num1 = int(input("단: "))

print(f"단: {num1}")
for i in range(1,10):
    num2 = num1 * i
    print(f"{num1} * {i} = {num2}")