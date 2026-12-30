# list_exam3.py
'''
리스트의 요소를 몇 개 만들까요? 5
리스트에 추가될 값을 입력하세요:___
리스트에 추가될 값을 입력하세요:___
리스트에 추가될 값을 입력하세요:___
리스트에 추가될 값을 입력하세요:___
리스트에 추가될 값을 입력하세요:___
 => for문을 통해 데이터 입력 받는 작업을 처리
 => 입력받은 데이터를 빈 리스트에 추가 (list_test3.py에서 사용된 메소드를 활용)
                -----------
                list_test2.py에서 참고

    => 추가하고 싶은 요소의 갯수는 for문을 실행할 횟수를 결정하는 값이므로 range에서 사용

    1)빈 리스트 만들기
    2) 입력받은 요소 갯수만큼 for문이 실행되는지 확인
    3)for문이 실행되는 동안 입력데이터를 입력 받을 수 있도록 확인
    4) 입력받은 값을 리스트에 추가하기 (list_test3.py)
    5) 추가가 완료되면 리스트의 값을 출력하기
    6) 추가가 완료되면 리스트의 값을 거꾸로 출력하기(list_exam2.py)
    7) 추가가 완료된 리스트에 저장된 모든 요소의 총합과 평균 구해서 출력하기 (list_exam1.py)
        요소의 합:
        요소의 평균:
'''

list1 = []
num = int(input("리스트의 요소를 몇 개 만들까요?"))
for i in range(num) :
    num1 = int(input("리스트에 추가될 값을 입력하세요:"))
    list1.append(num1)
print(list1)

for e in range(len(list1)-1, -1, -1):
    print(list1[e],end="")
print()

total = 0
for r in list1:
    total += r
avg = total/len(list1)
print(f"요소의 합:{total}\n요쇼의 평균:{avg}")

# 출력을 위한 for
for i in list1:
    print(i,"\t", end="")
print()