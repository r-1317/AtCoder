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
  B, R = map(int, input().split())

  print((30 - B) * (30 - R))

if __name__ == "__main__":
  main()