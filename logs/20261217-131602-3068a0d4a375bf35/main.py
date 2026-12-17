def is_isomorphic(a: str, b: str) -> bool:
  n = len(a)
  for i in range(n):
    for j in range(i+1,n):
      if (a[i] == a[j]) != (b[i]==b[j]):
        return False
  return True
    # Add your code here

a, b = input().split()
print(is_isomorphic(a, b))