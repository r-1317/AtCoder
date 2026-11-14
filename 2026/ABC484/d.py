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
  a_list = list(map(int, input().split()))

  ans = 1  # 動かさない分の1つ
  for i in range(N):  # もっといい方法あったと思う
    ans += i
  count_list = [0]*(N + 1)

  for i in range(N - 2, 0, -1):
    a = a_list[i]
    ans -= count_list[a]
    if a_list[i - 1] == a:
      ans -= i + 1
    else:
      count_list[a] += 1

  print(ans)

if __name__ == "__main__":
  main()