# A ~ Z까지 출력
# 문자열함수를 이용해서 작업하기 - ord함수, chr함수
#  [출력형식]
# ABCDEFG....Z




alpha = ""
print(ord("Z"))
# for code in range(65,91):


for code in range(ord("A"),ord("Z")+1) :
    alpha += chr(code) #alpha = alpha + chr(code)와 동일
print(alpha)

num1 = "A"

for i in range(26):
    print(chr(ord(num1)+i), end="")

print()
print("="*50)

for code in range(65,91):
    print(chr(code),end="")