import os
from atcoder.segtree import SegTree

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

  max_list = [0]
  min_list = [0]
  x = 0
  x_list = [0]

  for i in range(N):
    x += a_list[i]
    max_list.append(max(max_list[-1], x))
    min_list.append(min(min_list[-1], x))
    x_list.append(x)

  ic(max_list)
  ic(min_list)
  ic(x_list)

  max_seg = SegTree(lambda a, b: max(a, b), -10**17, x_list)
  min_seg = SegTree(lambda a, b: min(a, b), 10**17, x_list)

  ans = max_list[-1] - min_list[-1] + 1
  for i in range(N):
    ic(i)
    tmp_max = max_list[i]  # i番目の操作がなされる前
    tmp_max = max(tmp_max, max_seg.prod(i + 1, N + 1) - a_list[i]*2)
    tmp_min = min_list[i]  # i番目の操作がなされる前
    tmp_min = min(tmp_min, min_seg.prod(i + 1, N + 1) - a_list[i]*2)
    ans = max(ans, tmp_max - tmp_min + 1)
    ic(tmp_max, tmp_min)

  print(ans)

if __name__ == "__main__":
  main()