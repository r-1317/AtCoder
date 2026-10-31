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
  grid = [(input()) for _ in range(5)]
  ic(grid)

  ans = 5
  # 横方向
  for i in range(5):
    x = grid[i].count(".")
    ans = min(ans, x)

  # 縦方向
  for i in range(5):
    x = 0
    for j in range(5):
      if grid[j][i] == ".":
        x += 1
    ans = min(ans, x)

  # 斜め方向
  x = 0
  for i in range(5):
    if grid[i][i] == ".":
      x += 1
  ans = min(ans, x)
  x = 0
  for i in range(5):
    if grid[i][4 - i] == ".":
      x += 1
  ans = min(ans, x)

  print(ans)

if __name__ == "__main__":
  main()