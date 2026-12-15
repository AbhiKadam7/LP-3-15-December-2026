n=int(input("Enter the Number:"))
def fibIterative(n):
    a,b=0,1
    for i  in range(n):
        print(a,end=" ")
        a,b=b,a+b

def fibRecursive(n):
    if n==1 :
        return 1
    if n==0:
        return 0
    
    return (fibRecursive(n-1)+fibRecursive(n-2))

print("\nFibonacci Series using Iterative Approach")
fibIterative(n)

print("\nFibonacci Series using Recursive Approach")
for i in range(n):
    print(fibRecursive(i),end=" ")
    