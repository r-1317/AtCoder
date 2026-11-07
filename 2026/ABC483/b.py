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
  N, Q = map(int, input().split())
  k_list = list(map(int, input().split()))

  x_list = list(range(1, N+1))
  turn_list = [0]*N

  for k in k_list:
    x_list = list(reversed(x_list[0:k])) + x_list[k:]
    turn_list = list(reversed(turn_list[0:k])) + turn_list[k:]
    for i in range(k):
      turn_list[i] += 1

  ic(x_list)
  ic(turn_list)

  for i, x in enumerate(x_list):
    print(x * (-1)**turn_list[i])

if __name__ == "__main__":
  main()