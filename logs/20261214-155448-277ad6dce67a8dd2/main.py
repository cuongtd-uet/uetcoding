n = int(input())
side = input()
dem = 0
for _ in range(n):
  dem +=1
  if dem % 13 ==0:
    dem+=1
if dem % 2 ==0:
  if side == "R":
    print(dem)

  else:
    
    print(dem-1)

else:
  if side == "R":
    print(dem-1)

  else:
    print(dem)