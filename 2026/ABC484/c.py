import os
import sys

MyPC = os.path.basename(__file__) != "Main.py"
if MyPC:
  from icecream import ic
  ic.disable()
else:
  def ic(*args):
    return None

ic.enable() if MyPC else None

def main():
  N = int(input())
  a_list = list(map(int, input().split()))
  b_list = list(map(int, input().split()))

  if a_list == b_list:
    print("Yes")
    sys.exit()

  is_same_list = []
  for i in range(N):
    is_same_list.append(a_list[i] == b_list[i])

  l = -1
  r = -1
  for i in range(N):
    if not is_same_list[i]:
      if l < 0:
        l = i
      r = i

  left_slide_list = a_list[:]
  x = left_slide_list.pop(l)
  left_slide_list.insert(r, x)
  flag = True
  for i in range(N):
    if left_slide_list[i] != b_list[i]:
      flag = False
  if flag:
    print("Yes")
    sys.exit()

  right_slide_list = a_list[:]
  x = right_slide_list.pop(r)
  right_slide_list.insert(l, x)
  flag = True
  for i in range(N):
    if right_slide_list[i] != b_list[i]:
      flag = False
  if flag:
    print("Yes")
    sys.exit()

  print("No")

if __name__ == "__main__":
  main()