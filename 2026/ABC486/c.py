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
  N, K = map(int, input().split())
  S = input()

  lamps = [False]*N
  ans = 0
  for i in range(N):
    if S[i] == "." or lamps[i]:  # つける必要がないかすでについていたら飛ばす
      continue
    ans += 1
    lamps[i] = True
    idx = i + K
    while idx < N and S[idx] == "o" and not lamps[idx]:
      lamps[idx] = True
      idx += K

  print(ans)

if __name__ == "__main__":
  main()