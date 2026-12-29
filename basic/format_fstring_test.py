# 값 출력시 포맷팅
# {}기호가 출력될 값의 자리를 표시하는 기호
#  {}안에 할당되어 출력
print("{}  {}  {}".format(100, 200, 300))

# 순서에 대한 index를 지정해서 출력되도록 작업할 수 있다.
print("{0}  {2}  {1}".format(100, 200, 300))
# format()에서 서식지정자를 쓰려면 반드시 :을 추가하고 작업
# :앞에 index나 변수명을 지정할 수 있다.
print("{num1:05d}  {:5.1f}  {:15f}".format( 200, 300, num1=100))

# f string을 이용해서 사용
name = "방탄소년단"
age = 50
print(f"name={name}")
print(f"{name=}")
print(f"{age=}")