def rhombusPattern(n):
    for row in range(0,n):
        for space in range(0,row):
            print(" ", end = " ")
        for column in range(0,n):
            print("*", end= " ")
        print()

def oppsiteRhombusPattern(n):
    for row in range(0,n):
        for space in range(0,n-row-1):
            print(" ", end = " ")
        for column in range(0,n):
            print("*", end= " ")
        print()

testCase = int(input("Enter the number of test cases:"))
asking = input("Do you want to print rhombus pattern or opposite rhombus pattern? (Enter 'rhombus' or 'opposite'): ").strip().lower()
if asking == 'rhombus':
    for _ in range(testCase):
        n = int(input("Enter the size of the rhombus pattern:"))
        rhombusPattern(n)
elif asking == 'opposite':
    for _ in range(testCase):
        n = int(input("Enter the size of the opposite rhombus pattern:"))
        oppsiteRhombusPattern(n)