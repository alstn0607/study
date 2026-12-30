# list_exam1.py
# 88, 99, 77, 100, 99를 저장할 수 있는 리스트를 생성하고
# 점수의 총합과 평균을 계산해서 출력하기
'''
[출력형식]
점수총합:___
평균:___
'''

jumsu = [88, 99, 77, 100, 99]
total = 0
for i in jumsu:
    # total = total + i
    total += i
# avg = total / 5
avg = total/len(jumsu)
print(f"점수총합:{total}\n평균:{avg}")