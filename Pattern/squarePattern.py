def squarePattern(n):
    for row in range(0,n): # Outer loops which is representing the rows
        for column in range(0,n): # Inner loop which is representing the columns
            print("&", end=" ")
        print() # New line after each row

testCase = int(input("Enter the number of test cases:"))
for _ in range(testCase):
    n = int(input("Enter the size of the square pattern:"))
    squarePattern(n)