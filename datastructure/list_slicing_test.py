# list_slicing_test.py
# 리스트도 슬라이싱을 지원
list1 = list(range(0,101,10))
print(list1)
print(list1[2]) # 리스트에서 n번째 요소를 리턴
print(list1[2:4]) # 리스트의 요소 중 n번 요소부터 m-1의 요소를 리턴(2~3번 index)
print(list1[:5]) #처음(0)부터 n-1번째
print(list1[5:]) #n번 요소부터 마지막 요소까지
print(list1[:]) # 전체 요소를 리턴

print("-"*30)
print(list1[1:5:2]) #n번 요소에서 m-1까지의 요소 중 step을 적용한 index의 요소들
                #1, 3번 요소
print(list1[::2]) #0 20 40 60 80 100 step을 양수로 주면 앞에서 부터
print(list1[::-2]) # step을 음수로 주면 뒤에서 부터