def trianaglePattern(n):
    for row in range(0,n):
        for column in range(0,row+1):
            print(column+1,end=" ")
        print()

testCase = int(input("Enter the number of test cases:"))
for _ in range(testCase):
    n = int(input("Enter the size of the triangle pattern:"))
    trianaglePattern(n)    