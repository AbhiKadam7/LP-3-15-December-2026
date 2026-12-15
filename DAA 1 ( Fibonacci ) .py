# Fibonacci using Recursive and Non-Recursive methods

# Recursive function
def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)


# Non-Recursive function
def fibonacci_non_recursive(n):
    a = 0
    b = 1

    for i in range(n):
        print(a, end=" ")
        a, b = b, a+b


n = int(input("Enter number of terms: "))

print("\nRecursive Fibonacci:")
for i in range(n):
    print(fibonacci_recursive(i), end=" ")

print("\n\nNon-Recursive Fibonacci:")
fibonacci_non_recursive(n)

# Complexity Analysis
print("\n\nComplexity Analysis:")
print("Recursive:")
print("Time Complexity: O(2^n)")
print("Space Complexity: O(n)")

print("\nNon-Recursive:")
print("Time Complexity: O(n)")
print("Space Complexity: O(1)")
