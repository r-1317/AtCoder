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
  adj_list = [[] for _ in range(N)]
  for _ in range(N - 1):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    adj_list[u].append(v)
    adj_list[v].append(u)

  c_list = list(map(int, input().split()))

  dist_list_0 = [10**18]*N  # 頂点0からの距離
  queue = [0]
  dist_list_0[0] = 0
  while queue:
    new_queue = []
    for u in queue:
      for v in adj_list[u]:
        if dist_list_0[v] >= 10**18:
          dist_list_0[v] = dist_list_0[u] + 1
          new_queue.append(v)
    queue = new_queue

  max_dist_0 = max(dist_list_0)
  a = -1  # 直径の一方の点
  for i, d in enumerate(dist_list_0):
    if d == max_dist_0:
      a = i

  dist_list_a = [10**18]*N  # 頂点aからの距離
  queue = [a]
  dist_list_a[a] = 0
  while queue:
    new_queue = []
    for u in queue:
      for v in adj_list[u]:
        if dist_list_a[v] >= 10**18:
          dist_list_a[v] = dist_list_a[u] + 1
          new_queue.append(v)
    queue = new_queue

  max_dist_a = max(dist_list_a)
  b_list = []
  for i, d in enumerate(max_dist_a):
    if d == max_dist_a:
      b_list.append(i)

  # aだけが特異かどうか
  b = b_list[0]
  dist_list_b = [10**18]*N  # 頂点aからの距離
  queue = [b]
  dist_list_b[b] = 0
  while queue:
    new_queue = []
    for u in queue:
      for v in adj_list[u]:
        if dist_list_b[v] >= 10**18:
          dist_list_b[v] = dist_list_b[u] + 1
          new_queue.append(v)
    queue = new_queue

  max_dist_b = max(dist_list_b)
  if a in dist_list_b:
    flag = True
  else:
    flag = False

  ans = 0
  if flag:
    pass
  else:
    a_color = c_list[a]
    for b in b_list:
      if c_list[b] == a_color:
        ans += 1


if __name__ == "__main__":
  main()