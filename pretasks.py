
# find largest element in array
def largest(arr):
        
        largest = arr[0]
        for i in arr[1:]:
            if i > largest:
                largest = i
        
        return largest


# find min and max from array
def getMinMax(arr):

    minimum = maximum = arr[0]
    for i in arr[1:]:
        if i > maximum:
            maximum = i
        if i < minimum:
             minimum = i

    return minimum, maximum


# rotate array by one
def rotate(arr):
        
        temp = arr[-1]
        for i in range(len(arr)-1, 0, -1):
            arr[i] = arr[i-1]
            
        arr[0] = temp


# reverse a string
def reverseString(s):

    result = ""

    for i in range(len(s)-1, -1, -1):
        result += s[i]

    return result

# first occurence
def firstOccurence(self, txt, pat):
        
        for i in range(len(txt) - len(pat) + 1):
            if txt[i:i+len(pat)] == pat:
                return i

        return -1


# check if string is binary
def isBinary(s):

        for i in s:
            if i != "0" and i != "1":
                return False
            
        return True


# check if integer is prime
def isPrime(n):
        
        if n < 2:
            return False
        
        for i in range(2, int(n**0.5) +1):
            if n % i == 0:
                return False
                
        return True


# find gcd of two numbers
def gcd(a, b):

        for i in range(min(a, b), 0, -1):
            if  a % i == 0 and b % i == 0:
                return i


# find nth fibonacci number
def nthFibonacci(n):
        
        a = 0
        b = 1

        for i in range(n):
            a, b = b, (a + b)
            
        return a


# sum of elements of a matrix
def sumOfMatrix(mat):
        
        total = 0
        
        for row in mat:
            for num in row:
                total += num
        
        return total


# sum of elements of the main diagonal of a matrix
def sumOfMainDiagonal(mat):

    total = 0
    for i in range(len(mat)):
        total += mat[i][i]

    return total


# transpose of matrix
def transpose(self, mat: list[list[int]]) -> list[list[int]]:
        
        for i in range(len(mat)):
            for j in range(i+1, len(mat)):
                mat[i][j] , mat[j][i] = mat[j][i] , mat[i][j]
        
        return mat


# printing right angled triangle
def rightAngledTri(n):
    for i in range(n):
        for j in range(i+1):
            print("*", end="")

        print()


# printing centred pyramid
def centredPyramid(n):
    for i in range(n):
        for j in range(n-i-1):
            print(" ", end="")
        for j in range(2*i+1):
             print("*", end="")
        print()
        