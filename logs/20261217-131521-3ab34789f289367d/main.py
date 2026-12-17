def is_perfect_number(x:int) -> bool:
  tong = 0
  for i in range(1,x//2+1):
    if x % i == 0:
      tong += i
  return tong == x
      
    # Add your code here

x = int(input())
print(is_perfect_number(x))