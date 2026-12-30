'''
1번부터 9번까지 모든 항목은 구현을 하신 후 결과를 출력할 수 있도록 작업하세요
1. 다음과 같은 데이터를 이용하여 리스트를 작성하세요
    studentlist
    장동건,김범룡,장기용,이민호,RM,정국,지민,홉
2. 위의 리스트에 데이터를 마지막에 추가합니다.
    슈가,진,뷔
3. 홉의 이름을 제이홉으로 변경하기
4. studentlist 리스트에 저장된 모든 학생을 앞에서 부터, 뒤에서부터 각각 출력하기(슬라이싱이용)
5. studentlist 리스트를 내림차순으로 정렬한 후 3번 요소부터 모든 요소를 슬라이싱하기
6. 정우성을 장기용 오른쪽에 추가하세요
7. 슈가와 제이홉의 점수를 추가하세요(슈가와 제이홉이 저장된 요소에 수정되어 추가되는 것이므로 슈가값과 제이홉의 값은 지워집니다.)
    슈가:[100,90,80]
    홉:[88,77]
8. 슈가의 2번요소의 점수를 100으로 변경하세요
9. 슈가의 모든 점수를 슬라이싱을 이용해서 출력하세요(슈가의 점수만 출력합니다.)
'''

# 1번 배열생성
student_list = ["장동건", "김범룡", "장기용", "이민호", "RM", "정국", "지민", "홉"]
print(student_list)
print("="*50)

# 2번 슈가, 진, 뷔 추가하기
student_list = student_list + ["슈가", "진", "뷔"]
print(student_list)
print("="*50)

student_list.extend(["정백연", "장국영"])
print(student_list)
print("="*50)

#index 메소드
print(student_list.index("정백연")) #index 메소드는 지정한 요소의 index를 리턴
print("="*50)

# 3번 홉을 제이홉으로 수정
student_list[student_list.index("홉")] = "제이홉"
print(student_list)
print("="*50)

# 4번 뒤에서 출력 - 슬라이싱이용
print(student_list[::-1])
print("="*50)

# 5번 리스트를 내림차순으로 정렬 후 3번 요소부터 모든 요소 슬라이싱
student_list.sort()
print(student_list[3:])
print("="*50)

# 6번 정우성을 장기용 오른쪽에 추가
student_list.insert(7, "정우성")
print(student_list)
print("="*50)

# 7번 슈가와 제이홉의 점수 추가 
# 슈가:[100,90,80]
# # 홉:[88,77]
student_list[student_list.index("슈가")] = ["슈가 : ",[100,90,80]]
student_list[student_list.index("제이홉")] = ["홉 : ",[88,77]]
print(student_list)
print("="*50)

# 8번 슈가의 2번 요소의 점수를 100으로 변경
student_list[3][1][student_list[3][1].index(student_list[3][1][2])] = 100
print(student_list)
print("="*50)

# 9번 슈가의 모든 점수를 슬라이싱을 이용해서 출력
print(student_list[3][1][0:3])