def pyramidPattern(n):
    for row in range(n):
        for space in range(n-row-1):
            print(" ",end=" ")
        for column in range(row+1):
            print("*",end=" ")
        print()
testcase = int(input("Enter the number of rows for the pyramid pattern: "))
pyramidPattern(testcase)
