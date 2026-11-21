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
  A, B = map(int, input().split())

  if abs(A + B) == abs(A) + abs(B):
    print("Yes")
  else:
    print("No")

if __name__ == "__main__":
  main()