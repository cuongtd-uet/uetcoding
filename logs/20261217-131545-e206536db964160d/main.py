def fib(n: int) -> int:
  a, b = 0, 1
  for _ in range(1,n+1):
    a,b = b,a+b
  return a
    # Add your code here

n = int(input())
print(fib(n))