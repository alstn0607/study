# exam1.py를 수정해서 작업하세요
# 국어 = ___
# 국어, 수학, 영어, 총점, 평균을 모두 출력하기
# 1 - %d 와 같은 포맷문자열로 출력하기 - 평균 소수 2자리까지 출력
# 2 - format이용해서 출력하기 (평균은 기본출력)
# 3 - f-string이용해서 출력하기 (평균은 기본출력)

korean = 50
math = 30
english = 15
total = korean + math + english
avg = total / 3

print("국어 = %d 수학 =  %d 영어 =  %d 총점 =  %d 평균 =  %1.2f" % (korean, math, english, total, avg))

print("국어 = {} 수학 = {}  영어 = {}  총점 = {}  평균 = {}".format(korean, math, english, total, avg))

print(f"국어={korean}")
print(f"수학={math}")
print(f"영어={english}")
print(f"총점={total}")
print(f"평균={avg}")