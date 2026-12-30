# exam1.py에서 국어, 영어, 수학을 표준입력을 이용해서 입력 받아 작업
# 단축키
# Ctrl + Shift + L : 같은 단어 동시 선택
# 한 줄에 변수 여러 개 값 할당하기
# kor, eng, math = 100, 90, 88

korean = int(input("국어 : "))
math = int(input("수학 : "))
english = int(input("영어 : "))

total = korean + math + english
average = total / 3

print("총점 : ", total)
print("평균 : ", average)
