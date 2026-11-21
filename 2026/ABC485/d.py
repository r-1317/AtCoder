import os
import bisect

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
  S = input()

  l = -1
  r = 10**9
  mid_l_list = [-1]*3
  mid_r_list = [10**9]*3

  for i in range(3):
    c = chr(ord("A") + i)

    count = 0
    for j in range(N):
      if S[j] == c:
        count += 1
        if count == 1:
          l = max(l, j)
        elif count == 2:
          # mid_l = max(mid_l, j)
          mid_l_list[i] = j
        elif count > 2:
          break

    count = 0
    for j in range(N - 1, -1, -1):
      if S[j] == c:
        count += 1
        if count == 1:
          r = min(r, j)
        elif count == 2:
          # mid_r = min(mid_r, j)
          mid_r_list[i] = j
        elif count > 2:
          break

  ic(l, mid_l_list, mid_r_list, r)

  if -1 in mid_l_list or 10**9 in mid_r_list:
    print(0)
    return 0

  # ans = 0
  # limit = 10**9
  # for i in range(min(mid_l_list), N):  # Nでいけるか?
  #   for j in range(3):
  #     if i >= mid_l_list[j]:
  #       limit = min(limit, mid_r_list[j])
  #   if i >= limit:
  #     break
  #   ic(limit)
  #   ans += r - limit

  chr_idx_list = [[10**9] for _ in range(3)]
  for i in range(l + 1, r):
    c_ord = ord(S[i]) - ord("A")
    chr_idx_list[c_ord].append(i)

  for i in range(3):
    chr_idx_list[i].sort()

  ic(chr_idx_list)

  ans = 0
  for i in range(l+1, r):
    limit = -1
    for j in range(3):
      limit = max(limit, chr_idx_list[j][bisect.bisect_left(chr_idx_list[j], i)])
    ic(i, limit)
    if limit == 10**9:
      break
    ans += r - limit

  print(ans)

if __name__ == "__main__":
  main()