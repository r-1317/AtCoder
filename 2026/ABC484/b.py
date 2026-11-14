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
  K = int(input())
  a_list = list(map(int, input().split()))

  if 9 not in a_list:
    print(-1)
  else:
    print(min(a_list))

if __name__ == "__main__":
  main()