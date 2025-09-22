num = float(input("Enter a number: "))
def factorial(n):
    result = 1
    for i in range(1, n+1):   # 1 से n तक multiply करते जाएंगे
        result *= i
    return result

# Function call
num = 5
print("Factorial of", num, "is:", factorial(num))
