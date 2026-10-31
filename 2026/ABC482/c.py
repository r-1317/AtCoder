import os
import bisect

MyPC = os.path.basename(__file__) != "Main.py"
if MyPC:
  from icecream import ic
  ic.disable()
else:
  def ic(*args):
    return None

ic.enable() if MyPC else None

def main():
  H, W, N, Q = map(int, input().split())

  x_list = [-1, 10**18]
  y_list = [-1, 10**18]

  for _ in range(N):
    x, y = map(int, input().split())
    x_list.append(x)
    y_list.append(y)

  x_list.sort()
  y_list.sort()

  ic(x_list)
  ic(y_list)

  for _ in range(Q):
    query = list(map(int, input().split()))
    if query[0] == 1:
      u = query[1]
      d = query[2]
      ans = bisect.bisect_right(x_list, d) - bisect.bisect_left(x_list, u)
    else:
      l = query[1]
      r = query[2]
      ans = bisect.bisect_right(y_list, r) - bisect.bisect_left(y_list, l)
    ic(ans)
    print(ans)

if __name__ == "__main__":
  main()