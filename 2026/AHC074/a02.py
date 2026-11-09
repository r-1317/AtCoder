import os
from typing import Tuple, List
import sys

MyPC = os.path.basename(__file__) != "Main.py"
if MyPC:
  from icecream import ic
  ic.disable()
else:
  def ic(*args):
    return None

ic.enable() if MyPC else None

"""
## ストーリー
高橋店長は、ロボットが調理を担当する喫茶店「F喫茶」を開業することにした。 
店で働く調理用のロボットは、バーコードを見せると、それに対応する商品を作ってくれる。 F喫茶では多数の商品を提供する予定であり、高橋店長は各商品のバーコードを一枚ずつ紙に印刷しておくつもりだった。 
ところが開店当日になって、全ての商品のバーコードを印刷するには紙の枚数が足りないことに気がついた。
そこで高橋店長は、白・黒の模様を印刷し、ところどころに穴を開けた紙を重ね合わせることを思いついた。
重ね順を変えて様々なバーコードを表示できれば、商品数より少ない枚数の紙で全種類に対応できるはずである。
紙は専用の装置に重ねて入れ、正面に露出している部分をつまんで引き出し、好きな位置に差し戻すことができる。
今日提供する商品と、それぞれに対応するバーコードは決まっているが、注文が入る順番は分からない。
高橋店長は、開店前に紙の模様を工夫しておき、営業中の注文ミスと紙の入れ替えをなるべく少なくしたいと考えている。
限られた枚数の紙の設計と操作を工夫して、次々に届く注文を手際よくロボットに伝えてほしい。

## 概要
- バーコードの紙が192枚ある。
- 紙には64個の窓があり、白・黒・穴の3種類の状態がある。
- 白は`0`、黒は`1`、穴は`.`で表される。
- 窓から見えるマスが1つでもあるか紙は、取り出して任意の位置に差し戻すことができる。
- その操作を繰り返して、バーコードのパターンを作ることができる。
"""

N = 64  # バーコードの窓の数。64固定
K = 192  # 紙の枚数。192固定
P = 256  # 商品の種類数。256固定
R = 1024  # 注文の回数。1024固定

CACHE_SIZE = 32

def get_barcode(papers: List[str], paper_order: List[int]) -> str:
  """
  現在の紙の順番からバーコードを生成する。

  Args:
    papers: 紙の模様のリスト
    paper_order: 紙の順番

  Returns:
    現在のバーコード
  """
  barcode = ["0"] * N  # 初期状態は全て白
  for i in range(N):
    idx = 0
    while idx < K and papers[paper_order[idx]][i] == ".":
      idx += 1
    if idx < K:
      barcode[i] = papers[paper_order[idx]][i]  # 最初に見える紙の色をバーコードに反映
  return "".join(barcode)

def move_paper(papers: List[str], paper_order: List[int], k: int, d: int) -> Tuple[Tuple[int, int], List[int]]:
  """
  紙kを上からd番目に差し込む操作を行う。

  Args:
    papers: 紙の模様
    paper_order: 紙の順番
    barcode: 現在のバーコード
    k: 差し込む紙の番号
    d: 差し込む位置

  Returns:
    操作の結果と更新された紙の順番とバーコード
  """
  # 紙kを上からd番目に差し込む
  new_paper_order = paper_order[:]
  paper_k = new_paper_order.pop(paper_order.index(k))  # ここは計算量に改善の余地あり
  # ic(paper_k, d, paper_order.index(k))
  new_paper_order.insert(d, paper_k)
  # バーコードを更新  #
  # new_barcode = get_barcode(papers, new_paper_order)
  return (k, d), new_paper_order

def main():
  _, _, _, _ = map(int, input().split())  # N, K, P, Rは固定値なので無視
  patterns: List[str] = [input() for _ in range(P)]  # バーコードのパターンを商品の種類数分読み込む

  total_cost = 0
  papers: List[str] = []
  cache_set = set()  # キャッシュに入れるパターンの集合
  for i in range(N - 1):  # 最後以外の窓を黒と白にする紙を作る
    paper = "." * N  # 初期状態は全て穴
    paper_black = paper[:i] + "1" + paper[i+1:]  # i番目の窓を黒にする
    papers.append(paper_black)
    paper_white = paper[:i] + "0" + paper[i+1:]  # i番目の窓を白にする
    papers.append(paper_white)
  # 残りの枚数は商品のパターンで埋める。
  black_end_list = []  # 末尾が黒のパターンを集めるリスト
  white_end_list = []  # 末尾が白のパターンを集めるリスト
  for pattern in patterns:
    if pattern[-1] == "1":
      black_end_list.append(pattern)
    else:
      white_end_list.append(pattern)
  # 交互に白と黒のパターンを追加する
  for _ in range(CACHE_SIZE // 2):
    if black_end_list:
      new_paper = black_end_list.pop()  # 白または黒のパターンが無くなることは考慮しない
      papers.append(new_paper)
      cache_set.add(new_paper)
    if len(papers) >= K:  # 奇数で終わることはないと思うが、念のため
      break
    if white_end_list:
      new_paper = white_end_list.pop()
      papers.append(new_paper)
      cache_set.add(new_paper)
  for _ in range(K - len(papers)):  # 残りの紙は全て穴で埋める
    papers.append("." * N)
  for paper in papers:
    print(paper)  # 紙の模様を出力

  paper_order: List[int] = list(range(K))  # 紙の順番を初期化

  # ここからはこの解法固有の実装
  barcode = ["1"] * N  # 初期状態は全て黒
  for _ in range(R):
    order = int(input())  # 注文の番号を読み込む
    pattern = patterns[order]  # 注文に対応するバーコードのパターンを取得
    operations = []  # 入れ替え操作のリスト
    if paper_order[0] >= 2 * N - 2:  # キャッシュが先頭にあったらそれを末尾に移動する
      opperation, new_paper_order = move_paper(papers, paper_order, paper_order[0], 2 * N + CACHE_SIZE - 3)  # キャッシュの一番上の紙を一番下に移動する
      operations.append(opperation)
      paper_order = new_paper_order
      barcode = get_barcode(papers, paper_order)  # バーコードを更新

    if pattern in cache_set:  # 注文のパターンがキャッシュに含まれている場合は、それを一番上に持ってくるだけでよい
      while papers[paper_order[2 * N - 2]] != pattern:  # 注文のパターンがキャッシュの一番上に来るまで入れ替える
        opperation, new_paper_order = move_paper(papers, paper_order, paper_order[2 * N - 2], 2 * N + CACHE_SIZE - 3)  # キャッシュの一番上の紙を一番下に移動する
        operations.append(opperation)
        paper_order = new_paper_order
        if len(operations) == 101:
          # 色々と出力する
          ic(pattern)
          ic(papers[paper_order[2 * N - 2]])
          # ic(operations)
          # ic(paper_order)
          ic(patterns.index(pattern))
          ic(paper_order.index(patterns.index(pattern)))
          return 1
      # キャッシュの先頭を全体の先頭に持ってくる
      opperation, new_paper_order = move_paper(papers, paper_order, paper_order[2 * N - 2], 0)  # キャッシュの一番上の紙を全体の一番上に移動する
      operations.append(opperation)
      paper_order = new_paper_order
      barcode = get_barcode(papers, paper_order)  # バーコードを更新
    else:
      for i in range(N - 1):
        p = pattern[i]
        if p != barcode[i]:  # 現在のバーコードと異なる場合
          operations.append((paper_order[i * 2], i * 2 + 1))
          paper_order[i * 2], paper_order[i * 2 + 1] = paper_order[i * 2 + 1], paper_order[i * 2]  # 紙の入れ替え
      # 末尾の窓はキャッシュを1枚ローテーションすることで対応する
      if pattern[-1] != barcode[-1]:
        opperation, new_paper_order = move_paper(papers, paper_order, paper_order[2 * N - 2], 2 * N + CACHE_SIZE - 3)  # キャッシュの一番上の紙を一番下に移動する
        operations.append(opperation)
        paper_order = new_paper_order
      barcode = get_barcode(papers, paper_order)  # バーコードを更新
    print(len(operations))  # 操作の数を出力
    for op in operations:
      print(op[0], op[1])  # 操作の詳細を出力
    total_cost += len(operations)

  print("total_cost:", total_cost, file=sys.stderr)  # 合計コストを標準エラー出力に出力


if __name__ == "__main__":
  main()