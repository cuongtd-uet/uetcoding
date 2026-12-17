def swap(a, b) -> (int, int):
  return b,a
    # Add your code here

x, y = map(int, input().split())
x, y = swap(x, y)
print(x, y)