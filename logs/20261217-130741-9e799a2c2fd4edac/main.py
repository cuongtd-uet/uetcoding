s=eval(input())
print("[")
for i in range(len(s)):
  a=s[i]
  for j in range(len(a)):
    print(a[j],end=", ")
print("]")