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
  N, M = map(int, input().split())
  a_list = list(map(int, input().split()))

  for _ in range(M):
    x, y = map(int, input().split())
    idx = a_list.index(x)
    a_list[idx] = y

  a_list.sort()
  print(*a_list)

if __name__ == "__main__":
  main()