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
  T = int(input())
  for _ in range(T):
    N, M = map(int, input().split())
    u_v_c_list = [list(map(int, input().split())) for _ in range(M)]
    u_v_c_list.sort(reverse=True, key=lambda x: x[2])
    max_weight_list = [[[10**18, 0]] for _ in range(N + 1)]
    for u, v, c in u_v_c_list:
      # まずはuからvへ
      if max_weight_list[u][-1][0] == c:
        w = max_weight_list[u][-2][1]
      else:
        w = max_weight_list[u][-1][1]
      w += c
      if max_weight_list[v][-1][0] == c:
        max_weight_list[v][-1][1] = max(max_weight_list[v][-1][1], w)
      elif max_weight_list[v][-1][1] < w:
        max_weight_list[v].append([c, w])
      # 次にvからuへ
      if max_weight_list[v][-1][0] == c:
        w = max_weight_list[v][-2][1]
      else:
        w = max_weight_list[v][-1][1]
      w += c
      if max_weight_list[u][-1][0] == c:
        max_weight_list[u][-1][1] = max(max_weight_list[u][-1][1], w)
      elif max_weight_list[u][-1][1] < w:
        max_weight_list[u].append([c, w])

    ans = -1
    for i in range(N + 1):
      ans = max(ans, max_weight_list[i][-1][1])

    ic(ans)
    print(ans)

if __name__ == "__main__":
  main()