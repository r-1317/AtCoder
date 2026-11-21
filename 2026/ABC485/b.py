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
  N, M  = map(int, input().split())
  s_list = [(input()) for _ in range(N)]

  for i in range(N):
    if s_list[i] == "x"*M:
      print(f"Faucet {i+1}")
      return 0

  for i in range(M):
    c = s_list[0][i]
    if c == "x":
      print(f"Drain {i+1}")
      return 0

if __name__ == "__main__":
  main()