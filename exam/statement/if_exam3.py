# score를 입력 받아 다음과 같이 평가해서 출력하세요

# score점수의 값이 90 ~ 100 : A학점
# score점수의 값이 80 ~  89 : B학점
# score점수의 값이 70 ~  79 : C학점
# score점수의 값이 60 ~  69 : D학점
# score점수의 값이 0 ~   59 : F학점

# [출력형식]
# 점수: 99 - A학점

# 과 같이 출력하기

score = int(input("점수:"))
if score < 0 or score > 100 :
    print("잘못입력")
elif score >= 90 :
    print(f"{score} - A학점")
elif score >= 80 :
    print(f"{score} - B학점")
elif score >= 70 :
    print(f"{score} - C학점")
elif score >= 60 :
    print(f"{score} - D학점")
else :
    print(f"{score} - F학점")