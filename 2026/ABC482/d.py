import os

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
  x_list = list(map(int, input().split()))

  # 左端の場合
  print((x_list[-1] - x_list[0]) // 2)

  # 両側に人がいる場合
  for i in range(1, N - 1):
    # 先に左に行く
    l = -1
    l = max(l, (x_list[i] - x_list[0]) // 2)
    l = max(l, (x_list[i] - x_list[i - 1]) // 2 + (x_list[-1] - x_list[i]) // 2)
    # 先に右に行く
    r = -1
    r = max(r, (x_list[-1] - x_list[i]) // 2)
    r = max(r, (x_list[i + 1] - x_list[i]) // 2 + (x_list[i] - x_list[0]) // 2)
    ans = min(l, r)
    print(ans)

  # 右端の場合(左端と同じ)
  if N > 1:
    print((x_list[-1] - x_list[0]) // 2)

if __name__ == "__main__":
  main()