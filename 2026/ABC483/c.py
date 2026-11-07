import os
from atcoder.segtree import SegTree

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

  first_list = [0]*(N+1)
  second_list = [[] for _ in range(N+1)]

  for _ in range(M):
    a, b = map(int, input().split())
    first_list[a] += 1
    second_list[a].append(b)

  tops = []
  max_vote = max(first_list)
  for i in range(N + 1):
    if first_list[i] == max_vote and len(tops) < 2:
      tops.append(i)

  second_max = -1
  second_max_idx = -1
  for i in range(N + 1):
    if second_max < first_list[i] < max_vote:
      second_max_idx = i
      second_max = first_list[i]

  tops.append(second_max_idx)

  seg = SegTree(lambda a, b: max(a, b), 0, first_list)

  ic(first_list)
  ic(second_list)

  for i in range(1, N+1):
    seg.set(i, 0)
    for b in second_list[i]:
      x = seg.get(b)
      seg.set(b, x + 1)
    max_vote = seg.all_prod()
    for candidate in sorted(tops + second_list[i]):
      if seg.get(candidate) == max_vote:
        ans = candidate
        break
    print(ans)
    # もとに戻す
    seg.set(i, first_list[i])
    for b in second_list[i]:
      seg.set(b, first_list[b])


if __name__ == "__main__":
  main()