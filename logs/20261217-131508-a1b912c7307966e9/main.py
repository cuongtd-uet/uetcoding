def factorial(n: int) -> int:
  gt = 1
  for i in range(1,n+1):
    gt *= i
  return gt
    
    # Add your code here

n = int(input())
print(factorial(n))