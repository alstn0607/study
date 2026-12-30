# 리스트에서 사용할 수 있는 기능
list1 = list(range(1,20,2))
print(list1)
print("-"*50)

# reversed 함수를 이용해서 range 생성 후 리스트로 변환
# range에 포함된 값이 reverse 되어 생성
list2 = list(reversed(range(1,20,2)))
print(list2)
print("-"*50)

# 리스트에 요소를 추가하기
# append 메소드를 이용해서 요소를 리스트에 추가할 수 있다.
list1.append(21)
print(list1)
print("-"*50)

# list1을 통해서 액세스할 수 있는 리스트의 2번 요소(3번째 요소)
list1[2] = 50
print(list1)
print("-"*50)


subject_list = [88, 99, 77, 100, 99]
print(subject_list)


print("-"*50)
# reverse()를 이용해서 리스트의 요소를 뒤집기
subject_list.reverse()
print(subject_list)

print("-"*50)

# sort를 사용해서 정렬하기 - 옵션을 정의하지 않으면 오름차순이 기본
subject_list.sort()
print("오름차순정렬")
print(subject_list)
print("-"*50)

# sort를 사용해서 정렬하기 - 내림차순정렬
subject_list.sort(reverse=True)
print("내림차순정렬")
print(subject_list)
print("-"*50)

# insert를 이용해서 리스트 중간에 요소 삽입하기
# insert(1, 55)
#       ___ ___
#       index될 값
subject_list.insert(1, 55)
print("insert를 이용해서 삽입하기")
print(subject_list)
print("-"*50)

# remove
subject_list.remove(99)
print("remove를 이용해서 요소 삭제하기")
print(subject_list)
print("-"*50)

# pop을 이용해서 맨 뒤의 값을 꺼내기(삭제하기)
# pop은 호출 후에 꺼낸 요소의 값을 리턴
value1 = subject_list.pop()
value2 = subject_list.pop()
print(f"pop을 이용해서 꺼낸 값: {value1},{value2}")
print("pop을 이용해서 맨 뒤의 요소 꺼내기(삭제하기)")
print(subject_list)
print("-"*50)
