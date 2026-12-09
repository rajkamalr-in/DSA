def hollowSquarePattern(n):
    for row in range(0,n):
        for column in range(0,n):
            if row == 0 or row == n - 1 or column == 0 or column == n - 1:
                print("*",end=" ")
            else:
                print(" ",end=" ")
        print()
testCase = int(input("Enter the number of test cases:"))
for _ in range(testCase):
    n = int(input("Enter the size of the hollow square pattern:"))
    hollowSquarePattern(n)