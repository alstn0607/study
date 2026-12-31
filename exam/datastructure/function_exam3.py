'''
1. 컴퓨터 주사위를 던진다.
2. 사람도 주사위를 던진다.
3. 큰수가 나온쪽이 이긴다.
'''
import random
data = {} # 함수들이 이 변수를 가지고 공유한다. - 컴퓨터가 생각한 값, 사람이 입력한 값, 승부

def gameInit():
    data["computer"] = random.randint(1,6)
    data["person"] = int(input("1~6까지 중에 선택하세요"))

def getWinner():
    if  data["computer"] == data["person"]:
        data["winner"] = "무승부"
    elif data["computer"] > data["person"]:
        data["winner"] = "컴퓨터"
    else:
        data["winner"] = "사람"

def output():
    print(f"컴퓨터 : {data['computer']} 사람 : {data["person"]} 승리:{data["winner"]}")

gameInit()
getWinner()
output()