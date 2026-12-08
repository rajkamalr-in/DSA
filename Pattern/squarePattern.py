def squarePattern(n):
    for row in range(0,n): # Outer loops which is representing the rows
        for column in range(0,n): # Inner loop which is representing the columns
            print("&", end=" ")
        print() # New line after each row
n = int(input("Enter the size of the square pattern:"))
Result = squarePattern(n)