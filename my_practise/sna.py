# list_exam4.py

student_li = ["장동건", "김범룡", "장기용", "이민호", "RM", "정국", "지민", "홉"]
student_li[7] = "제이홉"
student_li.extend(["슈가", "진", "뷔"])

print(f"전체 슬라이싱 : {student_li[::]}")
print(f"역순 슬라이싱 : {student_li[::-1]}")

student_li.sort(reverse = True)
print(f"내림차순 정렬 후 슬라이싱 : {student_li[3::]}")

student_li.insert(6, "정우성")
print(f"정우성 추가 후 : {student_li}")

student_li[8] = [100, 90, 80]
student_li[2] = [88, 77]

student_li[8][1] = 100
print(f"슈가의 점수 : {student_li[8]}")