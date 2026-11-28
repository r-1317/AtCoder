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
  l_p_list = [list(map(int, input().split())) for _ in range(N)]

  dp_list = [[10**18]*(N + 1) for _ in range(N + 1)]
  dp_list[0][1] = 0

  for i in range(N - 1):
    l, p = l_p_list[i]
    for j in range(N):
      dp_list[i+1][j+1] = dp_list[i][j+1]
      if j < l or j == N:
        continue
      dp_list[i+1][j+1] = min(dp_list[i+1][j+1], dp_list[i][j] + p)

  l, p = l_p_list[-1]
  if l > N:
    print(-1)
    return 0
  ans = min(dp_list[-2][l:]) + p
  if ans >= 10**18:
    ans = -1
  print(ans)

if __name__ == "__main__":
  main()