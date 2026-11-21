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
  c_list = list(map(int, input().split()))

  ans_list = [10**9]*N
  current_colour = c_list[0]
  current_len = 10**9

  for i in range(1, N):
    if c_list[i] == current_colour:
      current_len += 1
    else:
      current_colour = c_list[i]
      current_len = 1
    ans_list[i] = min(ans_list[i], current_len)

  current_colour = c_list[-1]
  current_len = 10**9

  for i in range(N - 1, -1, -1):
    if c_list[i] == current_colour:
      current_len += 1
    else:
      current_colour = c_list[i]
      current_len = 1
    ans_list[i] = min(ans_list[i], current_len)

  print(*ans_list)

if __name__ == "__main__":
  main()