num1 = "2"
for row in range(1,6):
    for i in range(1,6):
            print((f"{num1}\t"),end=" ")
            if row ==3 and i == 3:
                  str1 = num1.replace("2", "너")
                  print(str1)
    print()